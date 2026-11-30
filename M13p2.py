#M13p2.py    Nick    11/28

def calculateAverages(studentGrades):
    studentAverages = []
    classTotals = [0.0, 0.0, 0.0]

    for studentName, gradeList in studentGrades.items():
        avgScore = sum(gradeList) / len(gradeList)
        studentAverages.append([studentName, avgScore])

        for i in range(len(gradeList)):
            classTotals[i] += gradeList[i]

    studentCount = len(studentGrades)
    classAverages = [total / studentCount for total in classTotals]
    return studentAverages, classAverages


def printReport(studentAverages, classAverages):
    print("Student Averages:")
    print(f"{'Student Name':<15} {'Average':>8}")
    print("-" * 24)
    for studentName, avgScore in studentAverages:
        print(f"{studentName:<15} {avgScore:>8.2f}")

    print("\nClass Averages by Grade:")
    print(f"{'Grade':<15} {'Average':>8}")
    print("-" * 24)
    for i, avgScore in enumerate(classAverages, start=1):
        print(f"{'Grade ' + str(i):<15} {avgScore:>8.2f}")


def main():
    studentGrades = {
        "Alice": [90, 88, 95],
        "Bob": [78, 82, 80],
        "Charlie": [85, 91, 87],
        "Diana": [94, 96, 92],
        "Evan": [75, 80, 79],
    }
    studentAverages, classAverages = calculateAverages(studentGrades)
    printReport(studentAverages, classAverages)


if __name__ == "__main__":
    main()
