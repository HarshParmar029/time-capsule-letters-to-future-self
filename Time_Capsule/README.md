<div align="center">

# ⏳ Time Capsule
### Letters to Your Future Self, built in Python

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![JSON](https://img.shields.io/badge/Storage-JSON-f59f00)
![Flask](https://img.shields.io/badge/Flask-Web%20UI-000000?logo=flask&logoColor=white)
![Status](https://img.shields.io/badge/Status-Complete-2f9e44)

**Seal a message today. It stays locked until the date you choose.**

</div>

---

## 📌 Project Details

| | |
|---|---|
| **Project** | Mini Project 4: Time Capsule, Letters to Your Future Self |
| **Course** | PWP (Programming with Python) |
| **Programme** | B.Tech ICT, Semester 3 |
| **Student** | Harsh Parmar |
| **Enrollment No.** | 92500133012 |
| **University** | Marwadi University, Rajkot |

## 🎯 Problem Statement

People set goals and make predictions but forget them before they can look back. This is a menu-driven Python program that stores messages as digital time capsules. Each capsule stays locked until a date chosen by its author.

## ✨ Features

- ✍ Create a capsule with a title, message and unlock date (`DD-MM-YYYY`)
- 📦 View all capsules with unlock date and status: **Locked** or **Ready**
- 📬 Open a capsule: the message shows only if it is ready, otherwise the days remaining
- 🔔 Show the locked capsule that will unlock next
- 💾 Capsules are saved to a file and loaded again at start
- 🛡️ Rejects an empty title, a duplicate title, a past date and a wrong date format
- 🌐 **Bonus:** Flask web dashboard with capsule cards and a JSON download button

## 🔐 How the Lock Survives a Restart

1. The **unlock date is saved in the file** with every capsule.
2. Every time a capsule is opened, the saved date is **compared with today's date**.
3. A locked message is **never printed** in any menu option (view all, next to unlock and open locked only show title, date and days).
4. In the web version, a locked message is **never sent to the browser**, because the server checks the date on every open.

A capsule is **Ready on or after** its unlock date.

## 🧱 Project Structure

```
Time_Capsule/
├── main.py            # Menu-driven program (while loop + if-elif-else)
├── capsule.py         # Capsule class, validation, file save/load
├── web_app.py         # Bonus: Flask web dashboard
├── capsules.json      # Saved capsules
├── requirements.txt   # Dependencies (flask, only for the web version)
├── screenshots/       # Menu and output screenshots
└── README.md
```

## 🧠 Concepts Used

| Concept | Application |
|---|---|
| Class | `Capsule` with title, message and unlock date |
| List | Holds all capsules |
| Dictionary | Each capsule is converted with `to_dict()` for saving and rebuilt with `from_dict()` on load |
| Loops | `while` runs the menu; `for` loops search capsules and find the next unlock |
| Date | `datetime.date` to check status and count days remaining |
| File handling | Capsules saved to `capsules.json` and loaded at start |
| Exception handling | Invalid dates, wrong format, empty or duplicate title, missing or damaged file |

## 🚀 Installation and Run

```bash
git clone https://github.com/<your-username>/time-capsule-letters-to-future-self.git
cd time-capsule-letters-to-future-self
```

**Command-line version** (no installation needed)
```bash
python main.py
```

**Web version** (then open http://127.0.0.1:5000)
```bash
pip install -r requirements.txt
python web_app.py
```

## 🖥️ Sample Run

```text
===== TIME CAPSULE =====
1. Create a capsule
2. View all capsules
3. Open a capsule
4. Next capsule to unlock
5. Exit
Enter your choice:
>> 1
Enter title:
>> My 4th Semester Goal
Enter message:
>> Build one project on my own.
Enter unlock date (DD-MM-YYYY):
>> 15-01-2027
Capsule sealed.
Enter your choice:
>> 3
Enter title:
>> My 4th Semester Goal
This capsule is locked. Come back in 45 days.
```

## 📸 Screenshots

| Menu | Create capsule |
|---|---|
| ![Menu](screenshots/01_menu.png) | ![Create](screenshots/02_create_capsule.png) |

| View all capsules | Open locked capsule |
|---|---|
| ![View](screenshots/03_view_all.png) | ![Locked](screenshots/04_open_locked.png) |

| Open ready capsule | Next to unlock |
|---|---|
| ![Ready](screenshots/05_open_ready.png) | ![Next](screenshots/06_next_unlock.png) |

### Error handling
![Errors](screenshots/07_error_handling.png)

### Still locked after restart
![Restart](screenshots/08_locked_after_restart.png)

### Missing file
![Missing](screenshots/09_missing_file.png)

### Web dashboard
![Web](screenshots/10_web_dashboard.png)

## 🛡️ Error Handling

| Wrong input | What happens |
|---|---|
| Empty title | "Title cannot be empty." |
| Duplicate title (any case) | "A capsule with this title already exists." |
| Empty message | "Message cannot be empty." |
| Wrong date format (`2026/12/12`) | "Wrong date format. Use DD-MM-YYYY" |
| Date that does not exist (`32-13-2026`) | "That date does not exist." |
| Past unlock date | "Unlock date cannot be in the past." |
| Opening a title that does not exist | "No capsule found with that title." |
| Invalid menu choice | "Please enter 1 to 5." |
| Missing `capsules.json` | "Starting with no capsules", no crash |
| Damaged or wrong-format file | "Starting fresh", no crash |
| Bad entry inside the file | Skipped, valid capsules still load |

## ✅ Test Cases

| # | Test | Expected result | Status |
|---|---|---|---|
| 1 | Create with a future date, then open | "This capsule is locked. Come back in N days." | Pass |
| 2 | Use today's date as unlock date, then open | Message is shown (Ready) | Pass |
| 3 | Wrong date format | Error shown, no capsule created | Pass |
| 4 | Past date | Error shown, no capsule created | Pass |
| 5 | Empty title | Error shown | Pass |
| 6 | Duplicate title | Error shown | Pass |
| 7 | Delete `capsules.json` and run | "No saved file found", no crash | Pass |
| 8 | Create future capsule, exit, restart, open | Still locked | Pass |
| 9 | Next to unlock with two locked capsules | The one with the earlier date | Pass |
| 10 | Next to unlock with no locked capsule | "No locked capsules." | Pass |

## ⚠️ Limitation

The lock works only inside the program. Anyone who opens the saved file can read the messages, so **do not store private information**. The lock also depends on the computer's date.

## ☑️ Requirement Checklist

- [x] Create a capsule (title, message, `DD-MM-YYYY` date)
- [x] View all capsules with Locked or Ready status
- [x] Open a capsule: message if ready, otherwise days remaining
- [x] Show the next capsule to unlock
- [x] Save on exit and load at start
- [x] Class, list, dictionary, loops, date, file handling, exception handling
- [x] Source code, saved capsule file and screenshots in the repo

## 👨‍💻 Author

**Harsh Parmar**, B.Tech ICT (Sem 3), Marwadi University
Enrollment No.: 92500133012

---
<div align="center">⏳ Write to your future self. Be kind to them.</div>
