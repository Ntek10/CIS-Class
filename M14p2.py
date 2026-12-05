#M14p2.py   Nick   12/04

class Employee:
    def __init__(self, firstName, lastName, salary):
        self.firstName = firstName
        self.lastName = lastName
        self.salary = salary
        self.email = f"{firstName.lower()}.{lastName.lower()}@company.com"

    def fullName(self):
        return f"{self.firstName} {self.lastName}"

    def calculateBonus(self, bonusRate):
        return bonusRate * self.salary


def main():
    empOne = Employee("Corey", "Schafer", 50000.0)
    empTwo = Employee("Test", "User", 60000.0)

    bonusRateInput = float(input("Enter bonus rate (for example, 0.10 for 10%): "))

    bonusOne = empOne.calculateBonus(bonusRateInput)
    bonusTwo = empTwo.calculateBonus(bonusRateInput)

    print(f"\nEmployee: {empOne.fullName()} | Email: {empOne.email}")
    print(f"Salary: ${empOne.salary:,.2f} | Bonus: ${bonusOne:,.2f}")

    print(f"\nEmployee: {empTwo.fullName()} | Email: {empTwo.email}")
    print(f"Salary: ${empTwo.salary:,.2f} | Bonus: ${bonusTwo:,.2f}")


if __name__ == "__main__":
    main()
