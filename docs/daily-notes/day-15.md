# Day 15 — Advanced Log Parsing and Normalization

## 1. Objective

The objective was to make our log parser more reliable by validating log entries, handling different timestamp formats, and normalizing severity levels.

Earlier, our parser could extract information from a correctly formatted log, but it did not properly handle invalid or incomplete entries.

## 2. Files Used

- `src/parser.py`
- `tests/test_parser.py`

## 3. Concepts Learned

### A. strip()

Removes unnecessary spaces and newline characters from the beginning and end of a string.

```python
parts = log_line.strip().split()
```

### B. split()

Divides a string into smaller parts using whitespace by default.

Example:

```python
"2026-11-24 09:06:10 ERROR Database failed".split()
```

Output:

```python
["2026-11-24", "09:06:10", "ERROR", "Database", "failed"]
```

### C. Severity Normalization

Converts severity levels into a consistent uppercase format.

```python
level = parts[level_index].upper()
```

For example, `error`, `Error`, and `ERROR` become `ERROR`.

### D. Sets and Membership

We used a set to store valid severity levels.

```python
VALID_LEVELS = {"INFO", "WARNING", "ERROR", "DEBUG", "CRITICAL"}
```

We check whether a level is valid using:

```python
if level not in VALID_LEVELS:
    level = "UNKNOWN"
```

### E. Handling Different Timestamp Formats

Our parser supports:

```text
2026-11-24 09:06:10 ERROR Database failed
```

And:

```text
2026-11-24T09:06:10 ERROR Database failed
```

The second format contains `T` between the date and time.

### F. datetime.strptime()

Used to validate whether a date and time follow the expected format.

```python
datetime.strptime
