# 📚 Library Management System

A desktop-based **Library Management System** developed using **Python Tkinter** and **MySQL**. The application helps manage books, student borrowing records, book issuing and returning, searching, and updating library information through a simple graphical user interface.

---

## 📌 Project Overview

The Library Management System provides an easy way for library administrators to manage book records and student borrowing details.

The application uses:

* **Python** for application development
* **Tkinter** for the graphical user interface
* **MySQL** for storing library data
* **PyMySQL** for connecting Python with MySQL

The main interface provides options such as **Add Book, Issue Book, Return Book, All Books, Search Book, Book Holders, Clear Screen, and Exit**.

---

## 🎯 Objectives

* Manage library book records digitally.
* Add new books to the library database.
* Update existing book information.
* Delete book records when permitted.
* Issue books to students.
* Manage returned books.
* Search books by name.
* View all available books.
* View book-holder/borrower records.
* Maintain book quantity automatically.

---

## 🛠️ Technologies Used

| Technology          | Purpose                         |
| ------------------- | ------------------------------- |
| Python              | Main programming language       |
| Tkinter             | Desktop GUI                     |
| ttk                 | Tables and scrollbars           |
| MySQL               | Database                        |
| PyMySQL             | Python-MySQL connectivity       |
| `messagebox`        | Alerts and notifications        |
| `functools.partial` | Passing parameters to functions |

The project imports Tkinter, `ttk`, `messagebox`, PyMySQL, and `partial` for these purposes.

---

## ✨ Features

### 📖 1. Add New Book

The system allows the administrator to add a new book with:

* Book ID
* Book Name
* Author
* Edition
* Price
* Quantity

All fields are validated before inserting the record into the database. Duplicate Book IDs are also checked.

---

### ✏️ 2. Update Book Details

Existing book information can be updated.

The administrator can modify:

* Book Name
* Author
* Edition
* Price
* Quantity

The updated information is stored in the MySQL database.

---

### 🗑️ 3. Delete Book

Books can be deleted from the system.

Before deleting a book, the system checks whether the book is currently present in a borrowing record. If it is being borrowed, deletion is prevented.

---

### 📚 4. View All Books

The **All Books** section displays library records in a table.

The table contains:

```text
Book ID
Book Name
Author
Edition
Price
Quantity
```

The application uses Tkinter's `Treeview` along with horizontal and vertical scrollbars to display the records.

---

### 🔎 5. Search Book

Users can search for a book using its name.

The system performs a database search using:

```sql
SELECT * FROM book_list
WHERE book_name LIKE %s
```

This allows partial book-name searches.

---

### 📤 6. Issue Book

The system allows a book to be issued to a student by entering:

* Book ID
* Book Name
* Student Roll Number
* Student Name
* Course
* Subject
* Issue Date
* Return Date

## When a book is successfully issued, its available quantity is reduced by one.

### 📥 7. Return Book

A student can be searched using their roll number to view their borrowed books.

The system allows the selected borrowing record to be deleted and increases the corresponding book quantity when the book is returned.

---

### 🔄 8. Issue Book Again

The system provides an **Issue Again** option that allows the return date of an existing borrowing record to be updated.

---

### 👨‍🎓 9. Book Holder Records

The **BookHolders** section displays all current borrowing records.

The records contain:

```text
Book ID
Book Name
Student Roll
Student Name
Course
Subject
Issue Date
Return Date
```

---

## 🔐 Borrowing Rules

The application includes some borrowing restrictions.

### Maximum 3 Books

A student can borrow a maximum of **3 books** at a time.

```text
Student → Maximum 3 Books
```

If the student has already borrowed three books, another book cannot be issued.

### Duplicate Borrowing

A student cannot borrow the same book again while it is already issued to them.

### Quantity Management

When a book is issued:

```text
Available Quantity = Available Quantity - 1
```

When a book is returned:

```text
Available Quantity = Available Quantity + 1
```

---

## 🗄️ Database

The application uses **MySQL** through the PyMySQL library.

The database connection is configured through a separate credentials module:

```python
import credentials as cr
```

The application uses the configured host, username, password, and database when connecting to MySQL.

### Main Tables

Based on the SQL queries in the project, the application uses:

#### `book_list`

Stores book information:

```text
book_id
book_name
author
edition
price
qty
```

#### `borrow_record`

Stores borrowing information:

```text
book_id
book_name
stu_roll
stu_name
course
subject
issue_date
return_date
```

---

## 🔄 System Workflow

```text
              ┌─────────────────────┐
              │ Start Application   │
              └──────────┬──────────┘
                         ↓
              ┌─────────────────────┐
              │ Library Dashboard   │
              └──────────┬──────────┘
                         ↓
       ┌─────────────────┼─────────────────┐
       ↓                 ↓                 ↓
   Add Book          Issue Book        Search Book
       ↓                 ↓                 ↓
   MySQL DB          Borrow Record     Book Records
       │                 │                 │
       └─────────────────┼─────────────────┘
                         ↓
                 ┌───────────────┐
                 │ Return Book   │
                 └───────┬───────┘
                         ↓
                 Update Quantity
                         ↓
                    MySQL DB
```

---

## 🖥️ User Interface

The application uses a Tkinter window with two main sections:

* **Main working area** for displaying forms and records.
* **Control area** containing the main library operations.

The window is configured with a size of `1070 × 540`.

---

## 📂 Project Structure

A recommended project structure is:

```text
Library-Management-System/
│
├── main.py
├── customs.py
├── credentials.py
├── README.md
└── database/
    └── library_management.sql
```

> Rename `main.py` according to the actual Python filename in your project.

---

## 📦 Installation

### 1. Install Python

Download and install Python 3.x.

Check the installation:

```bash
python --version
```

---

### 2. Install PyMySQL

```bash
pip install pymysql
```

Tkinter and `ttk` are generally included with standard Python installations on Windows.

---

## 🗄️ MySQL Setup

Install and start MySQL Server.

Create the database:

```sql
CREATE DATABASE library_management;
```

Select the database:

```sql
USE library_management;
```

Create the book table:

```sql
CREATE TABLE book_list (
    book_id INT PRIMARY KEY,
    book_name VARCHAR(255),
    author VARCHAR(255),
    edition VARCHAR(100),
    price DECIMAL(10,2),
    qty INT
);
```

Create the borrowing table:

```sql
CREATE TABLE borrow_record (
    book_id INT,
    book_name VARCHAR(255),
    stu_roll VARCHAR(50),
    stu_name VARCHAR(255),
    course VARCHAR(100),
    subject VARCHAR(255),
    issue_date VARCHAR(50),
    return_date VARCHAR(50)
);
```

---

## ⚙️ Database Configuration

Keep database credentials in a separate file such as:

```python
# credentials.py

host = "localhost"
user = "root"
password = "YOUR_MYSQL_PASSWORD"
database = "library_management"
```

**Important:** Never upload your real MySQL password to GitHub.

Add the credentials file to `.gitignore`:

```text
credentials.py
__pycache__/
*.pyc
```

---

## ▶️ How to Run

After setting up MySQL and installing the required Python package:

```bash
python main.py
```

The Library Management System window will open.

---

## 📋 Main Operations

| Operation    | Description                         |
| ------------ | ----------------------------------- |
| Add Book     | Add a new book                      |
| All Books    | Display all books                   |
| Search Book  | Search books by name                |
| Update Book  | Modify book details                 |
| Delete Book  | Delete a book record                |
| Issue Book   | Issue a book to a student           |
| Return Book  | Process a returned book             |
| Book Holders | View borrowing records              |
| Issue Again  | Update an existing borrowing record |
| Clear Screen | Clear the current interface         |
| Exit         | Close the application               |

---

## 📚 Learning Outcomes

This project helps demonstrate:

* Python GUI development
* Object-oriented programming
* Tkinter widgets
* MySQL database management
* CRUD operations
* SQL queries
* Database connectivity using PyMySQL
* Form validation
* Error handling
* Record management
* Library automation

---

## 🔮 Future Improvements

Possible improvements include:

* 🔐 Admin login and authentication
* 📅 Automatic date handling
* ⏰ Due-date reminders
* 💰 Fine calculation for late returns
* 📊 Library statistics dashboard
* 📱 Student login
* 📧 Email notifications
* 🔍 Advanced book filtering
* 📚 Category and genre management
* 🖼️ Book cover images
* 📈 Reports and analytics
* 🔒 Secure environment-based database credentials

---

## ⚠️ Security Note

The original project configuration contains a MySQL password. **Do not commit real database credentials to GitHub.** Store them in environment variables or a private configuration file and add that file to `.gitignore`.

---

## 👨‍💻 Author

**Balamurugan U**

B.E. Computer Science and Engineering
Artificial Intelligence & Machine Learning
Jerusalem College of Engineering

---

## ⭐ Conclusion

The **Library Management System** is a Python-based desktop application that provides essential library operations through a graphical interface. It combines **Tkinter GUI development with MySQL database management** to provide a simple system for managing books and student borrowing records.
