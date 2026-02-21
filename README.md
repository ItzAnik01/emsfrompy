# Employee Management System (Python + Tkinter + MySQL)

A desktop-based **Employee Management System** developed using **Python**, **Tkinter**, and **MySQL**.  
This application provides a clean and modern GUI to manage employee records with full **CRUD functionality** (Create, Read, Update, Delete).

---

## 🚀 Features

- 📋 View all employee records in a table (TreeView)
- ➕ Add new employees
- ✏️ Update existing employee details
- ❌ Delete employees with confirmation
- 🎨 Modern Tkinter UI using `ttk` styling
- 🗄️ Real-time MySQL database integration
- ✅ Input validation and error handling
- 🔄 Auto-refresh after every operation

---

## 🛠️ Technologies Used

- **Python 3**
- **Tkinter (ttk)**
- **MySQL**
- **mysql-connector-python**

---

## 📸 Application UI

- Dashboard-style layout  
- Input form for Name, Position, and Salary  
- Interactive employee table with scrollbar  

*(You can add screenshots here later)*

---

📌 How It Works

The app connects to a MySQL database on startup

Employee data is displayed using a TreeView

Selecting a row auto-fills the input fields

Buttons perform database operations instantly

Database connection safely closes on exit

🔐 Validation & Safety

Empty fields are not allowed

Salary must be a valid non-negative number

Delete action requires confirmation

Database connection errors are handled gracefully

📈 Future Improvements

🔍 Search & filter employees

📊 Salary analytics

👤 User authentication

📦 Export to CSV / Excel

🌙 Dark mode UI

👨‍💻 Author

Anik
Python | GUI Development | Database Applications

## 🧩 Database Structure

Create the database and table before running the app:

```sql
CREATE DATABASE employee_management_db;

USE employee_management_db;

CREATE TABLE employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    position VARCHAR(100) NOT NULL,
    salary DECIMAL(10,2) NOT NULL
);

