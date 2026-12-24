# Day 5 – Building Our First Log Collector

## 1. Today's Objective
Build a Python program that reads log files, cleans individual entries and stores them in a list.

## 2. Concepts Learned

- `open()` – Opens a file.
- `readlines()` – Reads individual lines into a list.
- `.strip()` – Removes unnecessary whitespace.
- `for` loop – Processes entries individually.
- `.append()` – Adds entries to a list.
- `with open()` – Opens a file and automatically closes it after use.
- `if cleaned_line:` – Skips empty entries.

## 3. Project Files Created

- `logs/app.log` – Contains sample application logs.
- `src/collector.py` – Contains our Python log collector.

## 4. Collector Code

```python
cleaned_logs = []

with open("logs/app.log", "r") as file:
    lines = file.readlines()

    for line in lines:
        cleaned_line = line.strip()

        if cleaned_line:
            cleaned_logs.append(cleaned_line)

print(cleaned_logs)
```

## 5. Practical Result

Successfully collected five log entries and removed unnecessary empty lines.

## 6. Debugging Lessons

- `print()` returns `None`; it should not be used to store cleaned text.
- Variable names must be consistent.
- Python reads empty lines too, so we need to filter them.

## 7. Revision Questions

1. What is a log collector?
2. What does `readlines()` return?
3. What is the difference between `read()` and `readlines()`?
4. Why do we use `.strip()`?
5. What does `.append()` do?
6. Why is `with open()` preferred?
7. Why do we skip empty lines?