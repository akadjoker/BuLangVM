# Collections: Array, Map, Set

## Array

```bulang
var arr = [10, 20, 30];
arr.push(40);
print(arr[0], arr.length());
```

## Map

```bulang
var m = {"score": 100, "name": "player"};
print(m.name);
```

Dynamic key form:

```bulang no_run
var key = "score";
var m = {[key]: 100, ["name"]: "player"};
print(m[key]);
```

## Set

```bulang no_run
var s = (1, 2, 2, 3);
print(len(s));
print(s.has(2));
s.add(4);
s.remove(1);
```

Notes:
- `()` is empty set
- `(expr)` is grouping
- `(a, b, c)` is set literal
