# Name: Aman kumar
# Roll Number: 11751
# Unit: 3
# Question Number: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"{self.emp_id:<6}{self.name:<14}{self.department:<14}"
              f"{type(self).__name__:<20}{self.calculate_salary():>12,.2f}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return super().calculate_salary() + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours):
        super().__init__(emp_id, name, department, hourly_rate)
        self.hours = hours

    def calculate_salary(self):
        return self.base_salary * self.hours


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, stipend)
        self.attendance = attendance

    def calculate_salary(self):
        return self.base_salary * self.attendance


staff = [
    FullTimeEmployee(101, "Priya", "Physics", 45000, 9000, 4500, 2000),
    PartTimeEmployee(102, "Aman", "English", 500, 42),
    Intern(103, "Reena", "Library", 10000, 0.95),
]
print("Monthly payroll (INR)")
print("ID    Name          Department    Contract                  Salary")
for employee in staff:
    employee.display_info()
print(f"Total expenditure: {sum(e.calculate_salary() for e in staff):,.2f}")
