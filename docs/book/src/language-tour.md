# Language Tour

A quick pass through core ideas.

```bulang
var name = "BuLang";
var nums = [1, 2, 3];
var info = {"engine": name};

if (len(nums) > 0) {
    print(info.engine);
}
```

Advanced syntax snapshot:

```bulang no_run
var uniq = (1, 2, 2, 3);

class Counter {
    var value;

    def init(v) {
        self.value = v;
    }

    def +(other) {
        return Counter(self.value + other.value);
    }
}

var total = Counter(2) + Counter(5);
print(total.value);
```

Next: jump into the syntax chapters.
