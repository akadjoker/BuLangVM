# Variables and Values

Declare with `var`.

```bulang
var a = 10;
var b = 3.14;
var ok = true;
var msg = "hi";
var none = nil;
```

Multi-assignment from multi-return:

```bulang
def pair() {
    return (7, 9);
}

var (x, y) = pair();
print(x, y);
```

Types are dynamic at runtime.
