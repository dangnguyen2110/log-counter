# Log Counter

Version 2 reads log levels from `logs.txt` and counts each level until it reaches the end of the file. It processes one line at a time, so it doesn't need to hold the entire file in memory.

## Run locally

You'll need Python 3.6 or later. No third-party packages are required.

If you already have the project, open a terminal in the project directory. Otherwise, clone it with Git first.

```bash
git clone https://github.com/dangnguyen2110/log-counter.git
cd log-counter
```

Run the program from the directory containing `logs.txt`.

```bash
python3 main.py
```

The included sample produces this summary.

```text
INFO: 4
WARN: 3
ERROR: 3
```

## Use your own data

Replace the contents of `logs.txt` with one label per line. For example,

```text
INFO
WARN
INFO
ERROR
```

The program removes leading and trailing whitespace, then matches each line against `INFO`, `WARN`, or `ERROR`. It skips blank lines and unrecognized labels such as `WARNING` and `info`. A line containing a timestamp or message is also skipped.

## Empty or missing files

- An empty file produces three zero counts. So does a file with no recognized labels.
- If `logs.txt` is missing, the program prints an error and skips the summary. Check the filename and run `pwd` to confirm your terminal is in the project directory.
