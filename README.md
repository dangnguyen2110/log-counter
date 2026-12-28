# Log Counter

Log Counter is a Python command-line tool that counts how often each log level appears. Version 1 reads entries from the keyboard and prints a summary after five valid entries.

## Run locally

You'll need Git and Python 3.6 or later. No third-party packages are required.

```bash
git clone https://github.com/dangnguyen2110/log-counter.git
cd log-counter
python3 main.py
```

If you've already cloned the repository, run `python3 main.py` from the project directory.

## Example session

Type one log level at each prompt and press Enter. Use exactly `INFO`, `WARN`, or `ERROR`. Entries are case-sensitive, and extra spaces count as part of the input.

```text
Enter log level: INFO
Enter log level: ERROR
Enter log level: WARNING
Invalid. Please try again
Enter log level: INFO
Enter log level: WARN
Enter log level: ERROR
INFO: 2
WARN: 1
ERROR: 2
```

Here, `WARNING` is rejected because the accepted label is `WARN`. Invalid entries don't count toward the five required entries.

## Change the number of entries
Edit `NUMBER_OF_LOGS` at the top of `main.py`. For example, set it to `100` to collect 100 valid entries before printing the summary.
