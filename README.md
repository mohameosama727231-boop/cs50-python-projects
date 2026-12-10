# Medicine Reminder System

## Overview

A Python command-line application originally developed
as my CS50P final project.

The application demonstrates practical Python programming,
input validation, time comparison, data management,
and automated software testing.

## Video Demo

https://streamable.com/ic2kz2

## Features

- Add reminders using the 24-hour HH:MM format.
- Validate reminder names and scheduled times.
- Display all active reminders.
- Manually check reminders matching the current system time.
- Handle invalid user inputs.
- Support multiple reminders scheduled at the same time.

## Technologies

- Python
- datetime
- pytest
- GitHub Actions

## Getting Started

Requires Python 3.11 or newer (recommended).

Run the application:

```bash
python project.py
```

## Automated Testing

Install the development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

Run the test suite:

```bash
python -m pytest -v
```

The test suite covers:

- Reminder creation
- Empty name validation
- Invalid time formats
- Boundary time values
- Reminder display
- Multiple simultaneous reminders
- Command-line workflow

GitHub Actions runs the automated tests on
Python 3.11 and Python 3.12.

## Project Structure

| File | Description |
| --- | --- |
| project.py | Main application |
| test_project.py | Automated tests |
| requirements.txt | Application dependencies |
| requirements-dev.txt | Testing dependencies |
| .github/workflows/tests.yml | Continuous integration |
| README.md | Project documentation |

## Limitations

This is an educational programming project.

Reminders are stored in memory and are lost when
the application closes.

The program does not provide background notifications,
persistent storage, or overdue reminder detection.

It should not be relied upon for real medication management.

## Development History

Originally developed as a CS50P final project.

Subsequent improvements to input validation, testing,
documentation, and continuous integration were made
with AI assistance.
