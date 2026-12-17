# Name: Ravi SHarma
# Roll Number: RU-25-11147
# Unit: Unit 3
# Question Number: 3.2

class Employee:
    def __init__(self, emp_id, name, dept, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.dept = dept
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id} | {self.name} | {self.dept} | {type(self).__name__} | {self.calculate_salary():.2f}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, dept, base_salary, bonus=0):
        super().__init__(emp_id, name, dept, base_salary)
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary * 1.30 + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, dept, rate, hours):
        super().__init__(emp_id, name, dept, 0)
        self.rate = rate
        self.hours = hours

    def calculate_salary(self):
        return self.rate * self.hours


class Intern(Employee):
    def __init__(self, emp_id, name, dept, stipend, attendance=1.0):
        super().__init__(emp_id, name, dept, stipend)
        self.attendance = attendance

    def calculate_salary(self):
        return self.base_salary * self.attendance


staff = [
    FullTimeEmployee("E1", "Dr. Rao", "CS", 55000, bonus=2000),
    PartTimeEmployee("E2", "Kiran", "Library", 300, 45),
    Intern("E3", "Nisha", "Lab", 12000, 0.95),
]

total = 0
for emp in staff:
    print(emp.display_info())
    total += emp.calculate_salary()
print("Total Monthly Expenditure:", f"{total:.2f}")
