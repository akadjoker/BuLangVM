#!/usr/bin/env python3
"""Run bulang code blocks from markdown files.

Default behavior:
- executes fenced code blocks with language tag `bulang`
- skips blocks tagged with `no_run` (example: ```bulang no_run)
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List

FENCE_START = re.compile(r"^```(?P<lang>[A-Za-z0-9_+-]+)(?P<rest>.*)$")
FENCE_END = re.compile(r"^```\s*$")


@dataclass
class ExampleBlock:
    path: Path
    start_line: int
    code: str


def iter_markdown_files(paths: Iterable[Path]) -> Iterable[Path]:
    for p in paths:
        if p.is_file() and p.suffix.lower() == ".md":
            yield p
        elif p.is_dir():
            for child in sorted(p.rglob("*.md")):
                yield child


def extract_bulang_blocks(md_path: Path) -> List[ExampleBlock]:
    lines = md_path.read_text(encoding="utf-8").splitlines()
    blocks: List[ExampleBlock] = []

    in_block = False
    run_block = False
    start_line = 0
    acc: List[str] = []

    for i, line in enumerate(lines, start=1):
        if not in_block:
            m = FENCE_START.match(line)
            if not m:
                continue
            lang = m.group("lang").lower()
            rest = m.group("rest").lower()
            if lang != "bulang":
                continue
            in_block = True
            run_block = "no_run" not in rest
            start_line = i + 1
            acc = []
            continue

        if FENCE_END.match(line):
            if run_block:
                blocks.append(ExampleBlock(md_path, start_line, "\n".join(acc) + "\n"))
            in_block = False
            run_block = False
            acc = []
            continue

        acc.append(line)

    return blocks


def run_block(block: ExampleBlock, bulang_bin: Path, cwd: Path) -> tuple[bool, str]:
    with tempfile.NamedTemporaryFile("w", suffix=".bu", delete=False, encoding="utf-8") as tmp:
        tmp.write(block.code)
        tmp_path = Path(tmp.name)

    try:
        proc = subprocess.run(
            [str(bulang_bin), str(tmp_path)],
            cwd=str(cwd),
            capture_output=True,
            text=True,
        )
        output = (proc.stdout or "") + (proc.stderr or "")
        return proc.returncode == 0, output
    finally:
        try:
            tmp_path.unlink(missing_ok=True)
        except OSError:
            pass


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate bulang code blocks in markdown docs.")
    parser.add_argument(
        "paths",
        nargs="+",
        help="Markdown files or directories to scan",
    )
    parser.add_argument(
        "--bulang",
        default="./bin/bulang",
        help="Path to bulang executable (default: ./bin/bulang)",
    )
    parser.add_argument(
        "--stop-on-fail",
        action="store_true",
        help="Stop at first failing block",
    )

    args = parser.parse_args()
    repo_root = Path.cwd()
    bulang_bin = Path(args.bulang)

    if not bulang_bin.exists():
        print(f"[error] bulang binary not found: {bulang_bin}", file=sys.stderr)
        return 2

    md_paths = list(iter_markdown_files(Path(p) for p in args.paths))
    if not md_paths:
        print("[warn] no markdown files found")
        return 0

    blocks: List[ExampleBlock] = []
    for md in md_paths:
        blocks.extend(extract_bulang_blocks(md))

    if not blocks:
        print("[warn] no runnable bulang blocks found")
        return 0

    passed = 0
    failed = 0

    for idx, block in enumerate(blocks, start=1):
        ok, out = run_block(block, bulang_bin, repo_root)
        loc = f"{block.path}:{block.start_line}"
        if ok:
            passed += 1
            print(f"[PASS] #{idx} {loc}")
            continue

        failed += 1
        print(f"[FAIL] #{idx} {loc}")
        if out.strip():
            print(out.rstrip())
        if args.stop_on_fail:
            break

    print(f"\nSummary: {passed} passed, {failed} failed, {len(blocks)} total")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
