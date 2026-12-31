class Employee:
    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary
        self.overtime_hours = []

    def add_overtime(self, hours):
        if hours > 0:
            self.overtime_hours.append(hours)
        else:
            print("Overtime hours must be positive.")

    def calculate_total_pay(self):
        if self.overtime_hours:
            return self.salary + sum(self.overtime_hours) * 50000
        else:
            return self.salary

    def __str__(self):
        return f"Employee Name: {self.name}\nEmployee ID: {self.employee_id}\nTotal Pay: {self.calculate_total_pay()} Toman"

    def __gt__(self, other):
        return self.calculate_total_pay() > other.calculate_total_pay()


employee1 = Employee("Ali Rezaei", 101, 8000000)
employee2 = Employee("Maryam Ahmadi", 102, 7500000)

employee1.add_overtime(2)
employee1.add_overtime(3)

employee2.add_overtime(4)
employee2.add_overtime(2)
employee2.add_overtime(1)

print("First Employee Information:")
print(employee1)

print("\nSecond Employee Information:")
print(employee2)

print("\nSalary Comparison:")
print(employee1 > employee2)

##niloufarasgari