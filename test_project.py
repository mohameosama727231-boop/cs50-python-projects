from project import add_reminder, view_reminders, check_due


def test_add_reminder():
    reminders = []
    # فحص الإضافة الناجحة
    assert add_reminder(reminders, "Aspirin", "08:00") == "Success: Reminder added for 'Aspirin' at 08:00."
    assert len(reminders) == 1

    # فحص إدخال اسم فارغ
    assert add_reminder(reminders, "", "12:00") == "Error: Medicine name cannot be empty!"

    # فحص تنسيق وقت خاطئ تماماً (مثل إدخال نص أو ساعات غير منطقية)
    assert add_reminder(reminders, "Panadol", "25:00") == "Error: Invalid time format! Please use HH:MM (e.g., 14:30)."
    assert add_reminder(reminders, "Panadol", "abc") == "Error: Invalid time format! Please use HH:MM (e.g., 14:30)."


def test_view_reminders():
    # فحص القائمة الفارغة
    assert view_reminders([]) == "No medicine reminders set yet."

    # فحص عرض القوائم الممتلئة
    test_reminders = [
        {"name": "Aspirin", "time": "08:00"},
        {"name": "Vitamin C", "time": "13:00"}
    ]
    expected = "Active Reminders:\n1. Aspirin - [08:00]\n2. Vitamin C - [13:00]"
    assert view_reminders(test_reminders) == expected


def test_check_due():
    test_reminders = [
        {"name": "Aspirin", "time": "08:00"},
        {"name": "Lipitor", "time": "22:00"}
    ]
    # فحص عندما يحين الوقت تماماً
    assert check_due(test_reminders, "08:00") == "⚠️ TAKE YOUR MEDICINE: Aspirin!"

    # فحص عندما لا يكون هناك أي دواء في الوقت الحالي
    assert check_due(test_reminders, "15:30") == "No medicines are due at this minute."
