import pytest

from project import add_reminder, view_reminders, check_due, main


def test_add_reminder():
    reminders = []

    result = add_reminder(reminders, "Sample A", "08:00")

    assert result == "Success: Reminder added for 'Sample A' at 08:00."
    assert reminders == [{"name": "Sample A", "time": "08:00"}]


@pytest.mark.parametrize("name", ["", "   "])
def test_empty_name(name):
    reminders = []

    assert add_reminder(reminders, name, "12:00") == (
        "Error: Medicine name cannot be empty!"
    )
    assert reminders == []


@pytest.mark.parametrize(
    "time_str",
    ["9:30", "09:3", "24:00", "12:60", "abc", ""]
)
def test_invalid_time(time_str):
    reminders = []

    assert add_reminder(reminders, "Sample A", time_str) == (
        "Error: Invalid time format! Please use HH:MM (e.g., 14:30)."
    )
    assert reminders == []


@pytest.mark.parametrize("time_str", ["00:00", "23:59"])
def test_valid_boundary_times(time_str):
    reminders = []

    result = add_reminder(reminders, "Sample A", time_str)

    assert result.startswith("Success:")
    assert reminders[0]["time"] == time_str


def test_view_reminders():
    assert view_reminders([]) == "No medicine reminders set yet."

    reminders = [
        {"name": "Sample A", "time": "08:00"},
        {"name": "Sample B", "time": "13:00"}
    ]

    expected = (
        "Active Reminders:\n"
        "1. Sample A - [08:00]\n"
        "2. Sample B - [13:00]"
    )

    assert view_reminders(reminders) == expected


def test_check_due():
    reminders = [
        {"name": "Sample A", "time": "08:00"},
        {"name": "Sample B", "time": "22:00"}
    ]

    assert "Sample A" in check_due(reminders, "08:00")
    assert check_due(reminders, "15:30") == (
        "No medicines are due at this minute."
    )


def test_multiple_due_reminders():
    reminders = [
        {"name": "Sample A", "time": "08:00"},
        {"name": "Sample B", "time": "08:00"}
    ]

    result = check_due(reminders, "08:00")

    assert "Sample A" in result
    assert "Sample B" in result


def test_command_line_workflow(monkeypatch, capsys):
    entries = iter([
        "9",
        "1",
        "Sample A",
        "08:00",
        "2",
        "4"
    ])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(entries)
    )

    main()

    output = capsys.readouterr().out

    assert "Invalid choice" in output
    assert "Success:" in output
    assert "Active Reminders:" in output
    assert "Sample A" in output
    assert "Goodbye" in output
