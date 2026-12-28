# Python MySQL Employee CRUD Application

A simple **Employee Management System** built using Python and MySQL. This project demonstrates the basic CRUD (Create, Read, Update, Delete) operations through a command-line interface.

## Features

This application supports the following functionalities:

- **Add Employee** – Insert new employee records into the MySQL database.
- **View Employees** – Retrieve and display existing employee records.
- **Update Employee** – Modify information of an existing employee.
- **Delete Employee** – Remove employee records from the database.

## Technologies Used

- **Python** – Main programming language.
- **MySQL** – Relational database management system.
- **MySQL Workbench** – Database administration and query management.
- **MySQL Connector/Python** – Connects Python to the MySQL database.

## Project Structure

```text
Python-MySQL-CRUD/
│
├── DbConnection.py     # MySQL database connection
├── main.py             # Main application and CRUD operations
└── README.md           # Project documentation
```

## Prerequisites

Before running the application, make sure you have installed:

1. Python 3.x
2. MySQL Server
3. MySQL Workbench
4. MySQL Connector/Python

Install the required Python package:

```bash
pip install mysql-connector-python
```

## Database Configuration

1. Open MySQL Workbench.
2. Connect to your MySQL Server.
3. Create a database for the application.

Example:

```sql
CREATE DATABASE employee_db;
```

4. Create an employee table according to the fields used in the Python application.

## Database Connection

Configure your MySQL credentials in `DbConnection.py`.

Example:

```python
import mysql.connector

class DbConnection:

    def __init__(self):
        self.connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="your_password",
            database="employee_db"
        )
```

**Note:** Replace the database credentials with your actual MySQL configuration.

## How to Run

1. Clone or download this repository.
2. Open the project directory.
3. Install the required dependencies.
4. Make sure your MySQL Server is running.
5. Execute the main Python application.

```bash
python main.py
```

6. Select an operation from the command-line menu.

## CRUD Operations

| Operation | Description |
|---|---|
| Create | Add a new employee record. |
| Read | Display employee records. |
| Update | Modify an existing employee record. |
| Delete | Remove an employee record. |

## Learning Objectives

This project is intended to practice and understand:

- Python functions and modular programming.
- Object-oriented programming (OOP).
- Database connectivity using Python.
- SQL queries and database operations.
- CRUD implementation.
- User input handling and menu-driven applications.

## Future Improvements

Potential enhancements for this project:

- Input validation and error handling.
- Search employees by ID or name.
- Improved command-line interface.
- Database transaction management.
- Logging and exception handling.

---

**Author:** [Your Name]

**Project:** Python MySQL CRUD Application

**Purpose:** Learning and practicing Python database integration.
