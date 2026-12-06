class Employee:
    # Class attribute: shared by every Employee
    company = "TechCorp"
    employee_count = 0

    def __init__(self, name, role):
        # Instance attributes: unique to each Employee
        self.name = name
        self.role = role
        Employee.employee_count += 1

emp1 = Employee("Alice", "Engineer")
emp2 = Employee("Bob", "Designer")

print(emp1.company)          # TechCorp (accessed via instance)
print(emp2.company)          # TechCorp
print(Employee.employee_count)  # 2

print(emp1.name)             # Alice
print(emp2.name)             # Bob