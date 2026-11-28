# Classes and Operators

Classes use `self` and an optional `init` constructor.

```bulang
class Player {
    var name;
    var hp;

    def init(name, hp) {
        self.name = name;
        self.hp = hp;
    }
}

var p = Player("Ada", 100);
print(p.name);
```

Operator overloads are methods named by operator symbol.

```bulang no_run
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
```

Supported overloadable operators:
`+ - * / % == != < > <= >=`
