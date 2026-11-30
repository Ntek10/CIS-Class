#M13p1.py     Nick    11/28

def main():
    studentGrades = {
        "Alice": 92.5,
        "Bob": 84.0,
        "Charlie": 78.5,
        "Diana": 95.0,
        "Evan": 88.0,
    }

    print(f"{'Student Name':<15} {'Grade':>8}")
    print("-" * 24)

    totalScore = 0.0
    for studentName, gradeValue in studentGrades.items():
        print(f"{studentName:<15} {gradeValue:>8.1f}")
        totalScore += gradeValue

    classAverage = totalScore / len(studentGrades)
    print("-" * 24)
    print(f"{'Class Average':<15} {classAverage:>8.1f}")


if __name__ == "__main__":
    main()
