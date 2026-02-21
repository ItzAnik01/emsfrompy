import tkinter as tk
from tkinter import ttk,messagebox
import mysql.connector

class EmployeeManagementSystem:
    def __init__(self,root):
        self.root=root
        self.root.title("Employee Management System")
        self.root.geometry("800x600")
        self.root.configure(bg="#f0f0f0")
        
        #Database Connection
        self.db_config = {
            'host': 'localhost',
            'user': 'root',
            'password': '',
            'database': 'employee_management_db'
            
        }
        self.conn = None
        self.cursor = None
        self.connect_db()
        
        #Styling
        self.style = ttk.Style()
        self.style.theme_use("clam") #use 'clam' for a modern look
        self.style.configure("TFrame", background="#f0f0f0", font=("Inter",10))
        self.style.configure("TButton", font=("Inter", 10, "bold"),padding=6, background="#4CAF50", foreground="white", borderwidth=0, relief="flat")  #flatbutton
        self.style.map("TButton", background=[('active', '#45a049')], foreground=[('active', 'white')])
        #dark green as hovwe,keep txt white
        self.style.configure("Treeview.Heading", font=("Inter", 10, "bold"))
        self.style.configure("Treeview", font=("Inter",10),  rowheight=25)
        self.style.map("Treeview", background=[('selected', '#a8d1ff')])
        #light blue on selection
        #main frame
        self.main_frame= ttk.Frame(root, padding="20")
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        #title label
        ttk.Label(self.main_frame,text="Employee Management Dashboard",font=("Inter", 18, "bold"), background="#f0f0f0", foreground="#333").pack(pady=10)
        
        #Input Frame
        self.input_frame=ttk.Frame(self.main_frame, padding="15", relief="groove", borderwidth=2, style="TFrame")
        self.input_frame.pack(pady=10, fill=tk.X)
        labels = ["Name:", "Position:", "Salary:"]
        self.entries = {}
        for i, text in enumerate(labels):
            ttk.Label(self.input_frame, text=text).grid(row=i, column=0, padx=5, pady=5,sticky="w")
            entry = ttk.Entry(self.input_frame, width=40, font=("Inter", 10))
            entry.grid(row=i, column=1, padx=5, pady=5, sticky="ew")
            self.entries[text.lower().replace(':', '')] = entry
            
        self.input_frame.grid_columnconfigure(1, weight=1)
        #allow entry field to expand
        
        #Buttons Frame
        self.button_frame = ttk.Frame(self.main_frame, padding="10", style="TFrame")
        self.button_frame.pack(pady=10, fill=tk.X)
        
        ttk.Button(self.button_frame, text="Add Employee", command = self.add_employee).grid(row=0, column=0, padx=5, pady=5)
        ttk.Button(self.button_frame, text="Update Employee", command = self.update_employee).grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(self.button_frame, text="Delete Employee", command = self.delete_employee).grid(row=0, column=2, padx=5, pady=5)
        ttk.Button(self.button_frame, text="Clear Fields", command = self.clear_fields).grid(row=0, column=3, padx=5, pady=5)
        for i in range(4):
            self.button_frame.grid_columnconfigure(i, weight=1)
            
        #Employee List Frame (Treeview)
        self.tree_frame=ttk.Frame(self.main_frame, padding="10", style="TFrame")
        self.tree_frame.pack(pady=10, fill=tk.BOTH, expand=True)
        
        #Scrollbar
        self.tree_scroll = ttk.Scrollbar(self.tree_frame)
        self.tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.employee_tree = ttk.Treeview(self.tree_frame, columns=("ID", "Name", "Position", "Salary"),show="headings",yscrollcommand=self.tree_scroll.set)
        self.employee_tree.pack(fill=tk.BOTH,expand=True)
        self.tree_scroll.config(command=self.employee_tree.yview)
        
        #define headings
        self.employee_tree.heading("ID", text="ID")
        self.employee_tree.heading("Name", text="Name")
        self.employee_tree.heading("Position", text="Position")
        self.employee_tree.heading("Salary", text="Salary")
        
        #define column width
        self.employee_tree.column("ID", width=50, anchor="center")
        self.employee_tree.column("Name", width=200, anchor="w")
        self.employee_tree.column("Position", width=150, anchor="w")
        self.employee_tree.column("Salary", width=100, anchor="e")
        
        # blind select event
        self.employee_tree.bind("<ButtonRelease-1>",self.select_employee)
        self.fetch_employees()
        
    def connect_db(self):
        """Establish a connection to the MySQL database."""
        try:
            self.conn=mysql.connector.connect(**self.db_config)
            self.cursor=self.conn.cursor()
        except mysql.connector.Error as err:
                messagebox.showerror("DB Connection Error",f"Error:{err}\n" "please ensure MySQL server is running " "database employee_management_db' exists,and""cred ential (user/password) are correct.")
                self.root.destroy() #Exit application if db connection fails
    def fetch_employees(self):
        """Fetches all employees from the database and displays them in the TreeView."""
        if not self.conn or not self.conn.is_connected():
            messagebox.showwarning("Database not connected","cannot fetch employees.database is not connected.")
            return
        for item in self.employee_tree.get_children():
            self.employee_tree.delete(item) #clear entries
        try:
            self.cursor.execute("SELECT id,name, position, salary FROM employees ORDER BY id DESC")
            #order by id for consistency
            rows=self.cursor.fetchall()
            for row in rows:
                self.employee_tree.insert("",tk.END, values=row)
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error",f"Failed to fetch employees:{err}")
    def clear_fields(self):
        """clears all input entry fields."""
        for entry in self.entries.values():
            entry.delete(0,tk.END)
    def add_employee(self):
        """Adds a new employee to the database."""
        if not self.conn or not self.conn.is_connected():
            messagebox.showwarning("Database Not connected","cannot add employee.Database is not connected.")
            return
        name=self.entries['name'].get().strip()
        position=self.entries['position'].get().strip()
        salary_str=self.entries['salary'].get().strip()
                
        if not name or not position or not salary_str:
            messagebox.showwarning("Input Error","All fields are required!")
            return
        try:
            salary=float(salary_str)
            if salary<0:
                messagebox.showwarning("Input Error","salary cannot be negative!")
                return
        except ValueError:
            messagebox.showwarning("Input Error","Salary must be a valid number!")
            return
        try:
            sql="INSERT INTO employees(name,position,salary) VALUES(%s,%s,%s)"
            self.cursor.execute(sql,(name,position,salary))
            self.conn.commit()
            messagebox.showinfo("Success","Employee added successfully!")
            self.clear_fields()
            self.fetch_employees() #refresh the list
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error",f"Failed to add employee:{err}")
    def update_employee(self):
        """updates an existing employee's details in the database."""
        if not self.conn or not self.conn.is_connected():
            messagebox.showwarning("Database Not Connected","Cannot update employee. Database is not connected.")
            return
        selected_item=self.employee_tree.focus()
        if not selected_item:
            messagebox.showwarning("Selection Error","Please select an employee to update.")
            return
        employee_id=self.employee_tree.item(selected_item,'values')[0]
        name=self.entries['name'].get().strip()
        position=self.entries['position'].get().strip()
        salary_str=self.entries['salary'].get().strip()
        if not name or not position or not salary_str:
            messagebox.showwarning("Input Error","All fields are required!")
            return
        try:
            salary=float(salary_str)
            if salary<0:
                messagebox.showwarning("Input Error","salary cannot be negative!")
                return
        except ValueError:
            messagebox.showwarning("Input Error","Salary must be a valid number!")
            return
        try:
            sql="UPDATE employees SET name=%s, position=%s, salary=%s WHERE id=%s"
            self.cursor.execute(sql,(name,position,salary,employee_id))
            self.conn.commit()
            messagebox.showinfo("Success","Employee updated successfully!")
            self.clear_fields()
            self.fetch_employees()
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error",f"failed to update employee:{err}")
    def delete_employee(self):
        """Deletes a selected employee from database."""
        if not self.conn or not self.conn.is_connected():
            messagebox.showwarning("Database not connected", "Cannot delete employee. Database is not connected.")
            return
        selected_item = self.employee_tree.focus()
        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select an employee to delete.")
            return

        employee_id = self.employee_tree.item(selected_item, 'values')[0]
        confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete employee ID: {employee_id}?")

        if confirm:
            try:
                sql = "DELETE FROM employees WHERE id=%s"
                self.cursor.execute(sql, (employee_id,))
                self.conn.commit()
                messagebox.showinfo("Success", "Employee deleted successfully!")
                self.clear_fields()
                self.fetch_employees()
            except mysql.connector.Error as err:
                messagebox.showerror("Database Error", f"Failed to delete employee: {err}")

    def select_employee(self,event):
        """populates input fields when an employee is selected in the Treeview."""
        self.clear_fields()
        selected_item=self.employee_tree.focus()
        if selected_item:
            values=self.employee_tree.item(selected_item,'values')
            self.entries['name'].insert(0,values[1])
            self.entries['position'].insert(0,values[2])
            self.entries['salary'].insert(0,values[3])
    def on_closing(self):
        """closes the database connection when the application is closed."""
        if self.cursor:
            self.cursor.close()
        if self.conn and self.conn.is_connected():
            self.conn.close()
        self.root.destroy()
if __name__=="__main__":
    root=tk.Tk()
    app = EmployeeManagementSystem(root)
    root.protocol("WM_DELETE_WINDOW",app.on_closing)
    root.mainloop()
