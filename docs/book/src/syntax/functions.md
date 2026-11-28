# Functions and Returns

Define functions with `def`.

```bulang
def add(a, b) {
    return a + b;
}

print(add(2, 3));
```

Multi-return is first-class:

```bulang
def dims() {
    return (1920, 1080);
}

var (w, h) = dims();
print(w, h);
```
