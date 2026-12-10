from datetime import datetime


def main():
    print("=== Medicine Reminder System ===")
    reminders = []

    while True:
        print("\n1. Add Medicine Reminder")
        print("2. View All Reminders")
        print("3. Check Due Medicines Now")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            med_name = input("Enter medicine name: ").strip()
            med_time = input("Enter time (HH:MM) in 24h format: ").strip()
            print(add_reminder(reminders, med_name, med_time))
        elif choice == "2":
            print("\n" + view_reminders(reminders))
        elif choice == "3":
            current_time = datetime.now().strftime("%H:%M")
            print(f"\nCurrent System Time: {current_time}")
            print(check_due(reminders, current_time))
        elif choice == "4":
            print("Stay healthy! Goodbye.")
            break
        else:
            print("Invalid choice, please select 1-4.")


def add_reminder(reminders, name, time_str):
    """Validate and add a reminder to the list."""
    name = name.strip()
    time_str = time_str.strip()

    if not name:
        return "Error: Medicine name cannot be empty!"

    try:
        parsed_time = datetime.strptime(time_str, "%H:%M")
        if parsed_time.strftime("%H:%M") != time_str:
            raise ValueError
    except ValueError:
        return "Error: Invalid time format! Please use HH:MM (e.g., 14:30)."

    reminders.append({"name": name, "time": time_str})
    return f"Success: Reminder added for '{name}' at {time_str}."


def view_reminders(reminders):
    if not reminders:
        return "No medicine reminders set yet."

    lines = ["Active Reminders:"]
    for i, rem in enumerate(reminders, 1):
        lines.append(f"{i}. {rem['name']} - [{rem['time']}]")
    return "\n".join(lines)


def check_due(reminders, current_time):
    due_list = []
    for rem in reminders:
        if rem["time"] == current_time:
            due_list.append(rem["name"])

    if not due_list:
        return "No medicines are due at this minute."

    return f"⚠️ TAKE YOUR MEDICINE: {', '.join(due_list)}!"


if __name__ == "__main__":
    main()
