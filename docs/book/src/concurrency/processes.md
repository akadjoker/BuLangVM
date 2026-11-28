# Processes and Frame

BuLang concurrency is process-based.

```bulang
process Worker() {
    loop {
        print("tick");
        frame;
    }
}

Worker();
ticks(1);
```

Useful built-ins:

- `process Name(...) { ... }`
- `frame;` or `frame(percent);`
- `ticks(dt);`
- `proc(id);`
- `get_id(ref);`
- `type ProcessName;`
