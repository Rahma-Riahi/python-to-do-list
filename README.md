# 📝  CLI - To-Do List App

A simple and powerful **command-line To-Do list application** built with Python.
It allows you to manage your daily tasks directly from the terminal.

---

## 🚀 Features

* ➕ Add new tasks
* 📋 List all tasks (with table display)
* ✏️ Update task title or status
* ✅ Mark tasks as done
* ❌ Delete tasks


---

## 🛠️ Tech Stack

* Python 3
* argparse (CLI commands)
* JSON (data storage)
* tabulate (table display)

---

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/to-do-cli.git
cd todo-cli
```

Install dependencies:

```bash
pip install tabulate
```

---

## ▶️ Usage

### Add a task

```bash
python todo.py add "Buy milk"
```

### List tasks

```bash
python todo.py list
```

### Update a task

```bash
python todo.py update 1 --title "Buy bread"
python todo.py update 1 --status done
```

### Delete a task

```bash
python todo.py delete 1
```


---

## 📁 Project Structure

```
todo-cli/
│── todo.py
│── tasks.json
│── README.md
```

---

## 🎯 What I Learned

* Building CLI applications with argparse
* File handling and JSON data management
* Implementing CRUD operations
* Writing clean and modular Python code

---

## 🚀 Future Improvements

* Add due dates and reminders
* Filter tasks by status
* Add colored output (rich library)
* Package as a global CLI tool

---



