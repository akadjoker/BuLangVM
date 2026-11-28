# Getting Started

Run BuLang directly:

```bash
./bin/bulang --version
./bin/bulang -e "print(1 + 2);"
```

Run a script file:

```bash
./bin/bulang demos/text_analyzer.bu
```

First script:

```bulang
def greet(name) {
    print("Hello, " + name + "!");
}

greet("World");
```

If you want local docs preview as a book, install `mdbook` and run `mdbook serve` in `docs/book`.
