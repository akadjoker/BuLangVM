# BuLangVM

A stack-based scripting language and VM focused on performance, predictable runtime behavior, and practical tooling for game and simulation workloads.

[![Website](https://img.shields.io/badge/Website-bulang.netlify.app-00D9FF?style=for-the-badge)](https://bulang.netlify.app/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![Playground](https://img.shields.io/badge/Try-Playground-FF006E?style=for-the-badge)](https://bulang.netlify.app/playground.html)

Try online: [Playground](https://bulang.netlify.app/playground.html) | [Demos](https://bulang.netlify.app/demos.html) | [Docs](https://bulang.netlify.app/docs.html)

## Current Language Status

This README reflects the current language/runtime in this repository branch.

- Concurrency model is process-based: `process`, `frame`, `ticks`, `proc`, `get_id`, `type`.
- There is no public `fiber` keyword in the current syntax.
- `switch/case` has no fallthrough by default.
- Multi-return is supported: `return (a, b)` and `var (x, y) = fn();`.
- Sets are supported with literal syntax `()` and `(1, 2, 3)`.
- Maps support dynamic keys with `[expr]: value` in map literals.
- Classes support operator overloading by declaring operator-named methods.
- Exceptions are supported: `try/catch/finally` and `throw`.
- Modules support `import`, `using`, and plugin loading via `require`.

## Quick Start

### Run the bundled binary

```bash
./bin/bulang --version
./bin/bulang scripts/main.bu
./bin/bulang -e "print(1 + 2);"
```

### Build from source (CMake)

```bash
cmake -S . -B build
cmake --build build -j
```

Expected executable output path:

```bash
./bin/bulang
```

If CMake reports a missing `libbu/embed_stdlib.cmake`, restore that helper file before building.

## Syntax Snapshot

### Multi-return

```bulang
def dims() {
    return (1920, 1080);
}

var (w, h) = dims();
print(w, h);
```

### Sets

```bulang
var s = (1, 2, 3);
s.add(4);
print(s.has(2));    // true
print(len(s));      // 4
```

Notes:
- `()` is an empty set.
- `(expr)` is grouping.
- `(a, b, c)` is a set literal.

### Map literal with dynamic keys

```bulang
var key = "score";
var m = {[key]: 100, ["name"]: "player1"};
print(m["score"]);  // 100
```

### Operator overloading

```bulang
class Vec2 {
    var x;
    var y;

    def init(x, y) {
        self.x = x;
        self.y = y;
    }

    def +(other) {
        return Vec2(self.x + other.x, self.y + other.y);
    }
}

var r = Vec2(1, 2) + Vec2(3, 4);
print(r.x, r.y);    // 4 6
```

Supported overloadable operators:

`+ - * / % == != < > <= >=`

### Processes and frame scheduling

```bulang
process Worker() {
    loop {
        // work
        frame;      // same as frame(100);
    }
}

Worker();
ticks(1);
```

## Built-in Modules

Current module names registered by runtime:

| Module |
|--------|
| `math` |
| `time` |
| `file` |
| `fs` |
| `path` |
| `os` |
| `socket` |
| `json` |
| `regex` |
| `zip` |
| `nn` |
| `base64` |
| `hex` |
| `hash` |
| `uuid` |

The `nn` module is available for neural-network workloads (`import nn;`).

Example:

```bulang
import math;
using math;

print(irand(1, 10));
print(math.round(3.14159, 2));
```

## Demos

The repository includes these demo scripts:

- `demos/data_pipeline.bu`
- `demos/hex_viewer.bu`
- `demos/http_client.bu`
- `demos/password_gen.bu`
- `demos/text_analyzer.bu`
- `demos/todo.bu`

Run with:

```bash
./bin/bulang demos/text_analyzer.bu
```

## Live Demos (GIFs)

| Demo | Demo | Demo |
|------|------|------|
| ![Boids](gifs/boids.gif) | ![Cast Light](gifs/castlight.gif) | ![Doom](gifs/doom.gif) |
| ![Mandelbrot](gifs/mandelbrot.gif) | ![Matrix](gifs/matrix.gif) | ![Particles](gifs/particles.gif) |
| ![Pendulum](gifs/pendum.gif) | ![Physics](gifs/physcs.gif) | ![Galax](gifs/galax.gif) |
| ![Plasma](gifs/plasma.gif) | ![Starfield](gifs/starfiled.gif) | ![Plataform](gifs/plataform.gif) |

![Pinball](gifs/pinabll.gif)

## Tests

Run a single script test:

```bash
./bin/bulang scripts/tests/test_new_features.bu
```

Run all script tests:

```bash
./scripts/run_tests.sh
```

## Documentation

- `docs/html/` static HTML docs (entry: `docs/html/index.html`)
- `docs/html/reference/` full generated API docs (`./scripts/docs/build_full_html_docs.sh`)
- `docs/book/` Wren-style docs scaffold (`docs/book/src` chapters + `SUMMARY.md`)
- [BULANG_SYNTAX_REFERENCE.md](BULANG_SYNTAX_REFERENCE.md) (most complete language reference)
- [API.md](API.md)
- [BUILTIN_METHODS.md](BUILTIN_METHODS.md)
- Built-in modules docs in `docs/builtins/`

## Notes

- If you are updating docs, use parser/runtime sources in `libbu/src/` as source of truth.
- Tests in `scripts/tests/` are a practical reference for currently supported syntax/features.

## Why BuLangVM

- Fast stack-based VM suitable for real-time scripting.
- Process-based concurrency for game/simulation loops.
- Practical module set (`math`, `regex`, `socket`, `json`, `nn`, and more).
- Script syntax that stays close to day-to-day gameplay and tooling tasks.

## License

BuLangVM is licensed under the MIT License. See [LICENSE](LICENSE).
