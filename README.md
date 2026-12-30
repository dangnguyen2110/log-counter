# Log Counter

Log Counter v2.1.0 reads `logs.txt` one line at a time and counts `INFO`, `WARN`, and `ERROR` entries. The report also shows how many lines failed validation and how many lines the program read in total.

## Run locally

Use Python 3.7 or later for the report order shown below. No third-party packages are required.

If you need a local copy, clone the repository with Git.

```bash
git clone https://github.com/dangnguyen2110/log-counter.git
cd log-counter
```

Run the program from the project directory so it can find `logs.txt`.

```bash
python3 main.py
```

## Sample report

The included `logs.txt` contains ten recognized labels and two lines that say `HELLO`.

```text
INFO: 4
WARN: 3
ERROR: 3
INVALID: 2
TOTAL: 12
```

## Use your own data

Put one label per line in `logs.txt`. The program trims whitespace from both ends of each line before checking the label. Matching is case-sensitive.

| Input line | Counted as |
| --- | --- |
| `INFO` with surrounding spaces | INFO |
| `WARN` | WARN |
| `ERROR` | ERROR |
| `info`, `WARNING`, or any unknown label | INVALID |
| A blank line or a line containing only spaces | INVALID |
| `ERROR Database unavailable` | INVALID |

Every line contributes to exactly one category. `TOTAL` includes invalid lines.

## Empty or missing files

- An empty file produces five zero counts.
- If the file is missing, the program prints an error and skips the report. Run `pwd` to check the current directory and confirm that it contains `logs.txt`.

## Run the tests

The test suite uses pytest. From the project directory on macOS or Linux, create a virtual environment and install the pinned development dependencies. The tests have been verified with Python 3.15.2.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements-dev.txt
python3 -m pytest -v
```

If the environment is already active and dependencies are installed, run just the last command.

The five cases in `test_main.py` check valid labels, empty input, invalid labels, mixed labels, and surrounding whitespace. Each case passes a list directly to `count_logs()`, so testing leaves `logs.txt` untouched.

## Reuse the counter

Importing `main` leaves file handling to the caller. Pass any iterable of strings to `count_logs()` to get a dictionary, then call `print_report()` if you want a terminal summary.

```python
from main import count_logs, print_report

counts = count_logs(["INFO", "WARN", "INFO"])
print_report(counts)
```
