# 📝 Python To-Do List Application

A simple command-line To-Do List application built using Python. The application allows users to create, manage, and track their daily tasks directly from the terminal. Tasks are stored in a text file, ensuring that data persists even after the program is closed.

---

## 🚀 Features

* Add new tasks
* View all tasks
* Delete tasks by task number
* Mark tasks as completed
* Persistent task storage using a text file
* Menu-driven command-line interface
* Automatic task saving and loading

---

## 📂 Project Structure

```text
To-Do List/
│
├── main.py       # Main application code
├── task.txt      # Stores all tasks
└── README.md
```

---

## 🛠 Technologies Used

* Python 3
* File Handling
* Lists
* Functions
* Loops
* Conditional Statements
* Enumerate Function

---

## 📖 How It Works

### Add Task

Users can add new tasks, which are stored in memory and automatically saved to a text file.

### View Tasks

Displays all saved tasks with numbering for easier identification.

### Delete Task

Allows users to remove tasks by selecting the corresponding task number.

### Mark Task as Done

Completed tasks are tagged with:

```text
--> DONE
```

The application prevents the same task from being marked as completed multiple times.

### Persistent Storage

All tasks are stored in `task.txt`, allowing tasks to remain available even after restarting the application.

---

## ▶️ Running the Project

1. Clone the repository

```bash
git clone https://github.com/alfiya3022/<repository-name>.git
```

2. Navigate to the project folder

```bash
cd <repository-name>
```

3. Run the application

```bash
python main.py
```

---

## 📸 Sample Menu

```text
Main Menu

1. Add Task
2. View Task
3. Delete Task
4. Mark as Done Task
5. Exit
```

---

## ⚡ Challenges Faced

* Understanding how to structure a menu-driven application using loops and functions.
* Implementing task persistence using file handling.
* Debugging duplicate task entries caused by incorrect file write operations.
* Managing task deletion using list indexing.
* Understanding the difference between list methods and string methods.
* Preventing multiple completion tags from being added to the same task.

---

## 🎯 Key Learnings

* Built a complete CRUD-style application from scratch.
* Practiced Python functions, loops, lists, and conditional statements.
* Learned file handling for saving and loading data.
* Used `enumerate()` for displaying numbered task lists.
* Improved debugging and problem-solving skills through real-world coding issues.
* Gained confidence in designing application logic before writing code.

---

## 🔮 Future Improvements

* Update/Edit existing tasks
* Task priorities
* Due dates and reminders
* Search functionality
* JSON or SQLite database integration
* Graphical User Interface (GUI)

---

## 👩‍💻 Author

**Alfiya Shaikh**

Aspiring Data Analyst | Python & SQL Learner

GitHub: https://github.com/alfiya3022
