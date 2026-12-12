#M15p1   nick    12/11

class Employee:
    def __init__(self, employeeName, annualSalary):
        self.employeeName = employeeName
        self.annualSalary = annualSalary

    def getName(self):
        return self.employeeName

    def getSalary(self):
        return self.annualSalary


class Manager(Employee):
    def __init__(self, employeeName, annualSalary):
        super().__init__(employeeName, annualSalary)

    def getLongTermBonus(self):
        return self.annualSalary * 0.40


# Instantiate two employees and two managers
empOne = Employee("Alex Rivera", 55000)
empTwo = Employee("Jordan Lee", 62000)

mgrOne = Manager("Taylor Morgan", 90000)
mgrTwo = Manager("Casey Brooks", 115000)

print("--- Employees ---")
print(empOne.getName(), "| Salary:", empOne.getSalary())
print(empTwo.getName(), "| Salary:", empTwo.getSalary())

print("\n--- Managers ---")
print(
    mgrOne.getName(),
    "| Salary:",
    mgrOne.getSalary(),
    "| Long Term Bonus:",
    mgrOne.getLongTermBonus(),
)
print(
    mgrTwo.getName(),
    "| Salary:",
    mgrTwo.getSalary(),
    "| Long Term Bonus:",
    mgrTwo.getLongTermBonus(),
)
