# employee.py

def write_employee(emp_id, emp_name, salary):
    file = open("employee.txt", "a")
    file.write(f"Employee ID: {emp_id}\n")
    file.write(f"Employee Name: {emp_name}\n")
    file.write(f"Salary: {salary}\n")
    file.write("----------------------\n")
    file.close()
