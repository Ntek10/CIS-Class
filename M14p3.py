#M14p3.py   Nick    12/04

districtRates = {
    "I": 250.00,
    "O": 500.00,
    "X": 800.00,
    "G": 250.00,
}


class Student:
    def __init__(self, firstName, lastName, districtCode, enrolledCredits):
        self.firstName = firstName
        self.lastName = lastName
        self.districtCode = districtCode.upper()
        self.enrolledCredits = enrolledCredits

    def computeTuition(self):
        ratePerCredit = districtRates.get(self.districtCode, 500.00)
        return self.enrolledCredits * ratePerCredit


def main():
    inDistrictStudent = Student("Jordan", "Lee", "I", 12)
    outDistrictStudent = Student("Taylor", "Brooks", "O", 9)
    internationalStudent = Student("Mei", "Chen", "X", 15)
    reciprocityStudent = Student("Alex", "Rivera", "G", 6)

    studentRoster = [
        inDistrictStudent,
        outDistrictStudent,
        internationalStudent,
        reciprocityStudent,
    ]

    print(f"{'Student Name':<18} {'Code':<6} {'Credits':>8} {'Tuition Owed':>14}")
    print("-" * 50)
    for studentItem in studentRoster:
        fullName = f"{studentItem.firstName} {studentItem.lastName}"
        tuitionOwed = studentItem.computeTuition()
        print(
            f"{fullName:<18} {studentItem.districtCode:<6} "
            f"{studentItem.enrolledCredits:>8} ${tuitionOwed:>13,.2f}"
        )


if __name__ == "__main__":
    main()
