# PC Diagnostics

A beginner Python project that displays system information and checks
whether the current drive meets a practice free-space threshold.

## Features

- Displays operating system, OS release, architecture, and Python version.
- Reports available disk space in GiB.
- Prints PASS when at least 10 GiB is available; otherwise prints WARNING.

The 10 GiB threshold is a project rule, not a complete assessment of PC health.
The disk check examines the drive containing the terminal's current folder.

## Requirements

Python 3. No additional packages are required.

## Run on Windows

Open a terminal in the project folder:

```powershell
py main.py
```

## Run the tests

```powershell
py -m unittest -v
```

Five tests cover 9, 9.99, 10, 10.01, and 11 GiB, checking values below,
exactly at, and above the threshold.

## Testing exercise

I temporarily changed the comparison from >= to >.
The test for exactly 10 GiB failed because the function returned a warning.
After restoring >=, all three tests passed.

This exercise demonstrates boundary testing and verification of a fix.