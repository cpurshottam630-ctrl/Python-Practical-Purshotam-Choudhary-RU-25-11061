# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 3 | Question: 3.2 - University Employee & Payroll System (Inheritance & Polymorphism)


class Employee:
    def __init__(self, emp_id, name, department, base_salary=0.0):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<14}{self.department:<12}"

    def role(self):
        return "Employee"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=20, da_pct=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):          # overridden
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus

    def role(self):
        return "Full-Time"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):          # overridden
        return self.hourly_rate * self.hours_worked

    def role(self):
        return "Part-Time"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department)
        self.stipend, self.attendance_pct = stipend, attendance_pct

    def calculate_salary(self):          # overridden
        factor = 1.0 if self.attendance_pct >= 75 else self.attendance_pct / 100
        return self.stipend * factor

    def role(self):
        return "Intern"


def main():
    staff = [
        FullTimeEmployee(101, "Anita Rao", "Computer Sc", 60000, 20, 10, 5000),
        FullTimeEmployee(102, "Vikram Shah", "Maths", 55000, 18, 8, 3000),
        PartTimeEmployee(201, "Neha Jain", "Physics", 500, 80),
        PartTimeEmployee(202, "Arjun Das", "Commerce", 450, 64),
        Intern(301, "Rahul Verma", "Computer Sc", 12000, 90),
        Intern(302, "Sara Khan", "Maths", 12000, 60),
    ]

    print("=" * 62)
    print(f"{'ID':<6}{'Name':<14}{'Dept':<12}{'Role':<11}{'Salary (Rs.)':>12}")
    print("=" * 62)
    total = 0
    for emp in staff:                       # polymorphic call
        pay = emp.calculate_salary()
        total += pay
        print(f"{emp.display_info()}{emp.role():<11}{pay:>12,.2f}")
    print("-" * 62)
    print(f"{'Total monthly expenditure':<43}{total:>12,.2f}")


if __name__ == "__main__":
    main()
