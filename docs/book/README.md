# BuLang Book (Wren-style)

This folder contains a book-style documentation scaffold focused on:

- small, practical examples
- short explanations
- clear chapter navigation
- separation between tutorial flow and reference links

## Local preview

If `mdbook` is installed:

```bash
cd docs/book
mdbook serve
```

Build static HTML:

```bash
cd docs/book
mdbook build
```

## Validate code examples

Run all runnable `bulang` code blocks in the book:

```bash
python3 scripts/docs/check_examples.py docs/book/src
```

By default, fenced blocks with language `bulang` are executed.

To skip a block, tag it with `no_run`:

```text
~~~bulang no_run
# example that needs network/files/etc
~~~
```

## Scope

This book is the newcomer-friendly layer.

For full low-level detail, keep using:

- `BULANG_SYNTAX_REFERENCE.md`
- `docs/builtins/*.md`
- `API.md`
