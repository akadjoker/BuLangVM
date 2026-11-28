# Control Flow

`if`, loops, `switch`, and `foreach` cover most scripting flow.

```bulang
var total = 0;

for (var i = 0; i < 5; i += 1) {
    total += i;
}

if (total > 5) {
    print("big");
} elif (total == 5) {
    print("equal");
} else {
    print("small");
}

switch (total) {
    case 10:
        print("ten");
    default:
        print("other");
}

var arr = [1, 2, 3];
foreach (v in arr) {
    print(v);
}
```
