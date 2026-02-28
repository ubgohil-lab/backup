import employee

emp_id = int(input("Enter Employee ID: "))
emp_name = input("Enter Employee Name: ")
salary = float(input("Enter Salary: "))

employee.write_employee(emp_id, emp_name, salary)

print("Employee details written to file successfully.")