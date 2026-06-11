import mysql.connector
from mysql.connector import Error

try:
  server_conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=""
  )
  server_cursor = server_conn.cursor()
  server_cursor.execute("CREATE DATABASE IF NOT EXISTS company_db")
  server_cursor.close()
  server_conn.close()

  conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="company_db"
  )
  cursor = conn.cursor()

  cursor.execute('''
    CREATE TABLE IF NOT EXISTS employee (
      id INT AUTO_INCREMENT PRIMARY KEY,
      first_name VARCHAR(50),
      last_name VARCHAR(50),
      age INT,
      department VARCHAR(50),
      salary FLOAT,
      role VARCHAR(50),
      managed_department VARCHAR(50)
    )
  ''')
  conn.commit()

except Error as e:
  print(f"Error connecting to MySQL: {e}")
  exit()


# Defines the main Employee entity
class Employee:
  all_employees = []

  # Initializes employee attributes
  def __init__(self, first_name, last_name, age, department, salary, role="Employee", managed_dept=None):
    self.first_name = first_name
    self.last_name = last_name
    self.age = age
    self.department = department
    self.salary = salary
    
    cursor.execute('''
      INSERT INTO employee (first_name, last_name, age, department, salary, role, managed_department)
      VALUES (%s, %s, %s, %s, %s, %s, %s)
    ''', (self.first_name, self.last_name, self.age, self.department, self.salary, role, managed_dept))
    conn.commit()
    
    self.emp_id = cursor.lastrowid 
    Employee.all_employees.append(self)

  # Update the department of an existing employee
  def transfer(self, new_department):
    self.department = new_department
    cursor.execute('UPDATE employee SET department = %s WHERE id = %s', (new_department, self.emp_id))
    conn.commit()
    print(f"Success: {self.first_name} transferred to {new_department}.")

  # Remove the employee from memory and the database
  def fire(self):
    if self in Employee.all_employees:
      Employee.all_employees.remove(self)
    
    cursor.execute('DELETE FROM employee WHERE id = %s', (self.emp_id,))
    conn.commit()
    print(f"Success: {self.first_name} has been fired and removed from the system.")

  def show(self):
    print(f"ID: {self.emp_id} | Name: {self.first_name} {self.last_name} | Age: {self.age} | Dept: {self.department} | Salary: ${self.salary}")

  @classmethod
  def list_employees(cls):
    if not cls.all_employees:
      print("No employees currently in the system.")
      return
      
    print()
    print("All Employees")
    for emp in cls.all_employees:
      emp.show()
    print()


# Manager entity
class Manager(Employee):
  def __init__(self, first_name, last_name, age, department, salary, managed_department):
    super().__init__(first_name, last_name, age, department, salary, role="Manager", managed_dept=managed_department)
    self.managed_department = managed_department

  def show(self):
    print(f"ID: {self.emp_id} | Name: {self.first_name} {self.last_name} | Age: {self.age} | Dept: {self.department} | Managed Dept: {self.managed_department} | Salary: **Confidential**")


def main_menu():
  while True:
    print("\n=== Employee Management System ===")
    print(" [add]  - Add a new employee or manager")
    print(" [list] - Show all employees")
    print(" [t]    - Transfer an employee")
    print(" [f]    - Fire an employee")
    print(" [q]    - Quit application")
    
    choice = input("Enter operation keyword: ").strip().lower()

    if choice == 'q':
      print("Exiting program. Goodbye!")
      cursor.close()
      conn.close()
      break
        
    elif choice == 'list':
      Employee.list_employees()
        
    elif choice == 'add':
      role = input("Is this a Manager ('m') or an Employee ('e')? ").strip().lower()
      
      if role not in ['m', 'e']:
        print("Invalid role. Returning to menu.")
        continue
          
      print("Please insert data for the new employee:")
      fname = input("First Name: ")
      lname = input("Last Name: ")
      age = int(input("Age: "))
      dept = input("Department: ")
      salary = float(input("Salary: "))
      
      if role == 'm':
        managed_dept = input("Managed Department: ")
        Manager(fname, lname, age, dept, salary, managed_dept)
        print(f"Manager {fname} added successfully!")
      elif role == 'e':
        Employee(fname, lname, age, dept, salary)
        print(f"Employee {fname} added successfully!")

    elif choice == 't':
      emp_id = int(input("Enter the ID of the employee to transfer: "))
      new_dept = input("Enter the new department: ")
      
      found = False
      for emp in Employee.all_employees:
        if emp.emp_id == emp_id:
          emp.transfer(new_dept)
          found = True
          break
      if not found:
        print("Employee ID not found.")

    elif choice == 'f':
      emp_id = int(input("Enter the ID of the employee to fire: "))
      
      found = False
      for emp in Employee.all_employees:
        if emp.emp_id == emp_id:
          emp.fire()
          found = True
          break
      if not found:
        print("Employee ID not found.")
          
    else:
      print("Invalid keyword. Please try again.")

if __name__ == "__main__":
  main_menu()