# Medicine Reminder System

### Video Demo: https://streamable.com/ic2kz2

### Description:
This is my CS50P final project, a simple and highly efficient Medicine Reminder System written in Python. The main objective of this application is to help users manage and remember their daily medication schedules, ensuring they never miss a dose. It is designed to run directly in a command-line interface (CLI) which makes it lightweight, fast, and incredibly easy to use for individuals of all ages.

With this program, users can seamlessly input the names of their medications along with the specific times they need to take them, formatted in a standard 24-hour cycle. The system maintains a clean and organized digital list of all registered prescriptions, displaying them clearly whenever requested.

Furthermore, the application features an automatic tracking mechanism that compares the computer's actual current system time with the registered times in the database. When a match is found or if a dose is overdue, it immediately alerts the user with a notification. This prevents any forgetfulness and assists in managing complex health schedules.

#### Main Features:
1. **Add Medicine Reminders**: Users can type in the exact name of their medication and set a precise hour and minute for their daily alarm.
2. **View All Reminders**: Formats and prints a beautiful, structured table of all active medication names and their scheduled times.
3. **Check Due Medicines**: Continuously checks and compares the actual time to determine if any medicine needs to be taken right now.

#### Project Structure:
- `project.py`: This is the heart of the application containing the primary execution loop and all core functionalities.
- `test_project.py`: Contains comprehensive unit tests written using the pytest library to thoroughly test each custom function.
- `requirements.txt`: Lists any external packages required to successfully run this python application.
- `README.md`: Explains the layout, detailed specifications, and installation steps of the project.
