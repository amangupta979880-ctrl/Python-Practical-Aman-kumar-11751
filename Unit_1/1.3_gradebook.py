# Name: Aman kumar
# Roll Number: 11751
# Unit: 1
# Question Number: 1.3

def number(prompt, low, high):
    while True:
        try:
            value = int(input(prompt))
            if low <= value <= high:
                return value
        except ValueError:
            pass
        print(f"Enter an integer from {low} to {high}.")


students = ()
for i in range(number("Student count: ", 1, 10000)):
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(number(f"Subject {j}: ", 0, 100) for j in range(1, 5))
    students += ((roll, name, marks),)

ranking = sorted(students, key=lambda row: sum(row[2]), reverse=True)
passed = 0
for roll, name, marks in ranking:
    total = sum(marks)
    percent = total / 4
    grade = "FDCBA"[sum(percent >= limit for limit in (40, 50, 60, 75))]
    print(f"{roll:8} {name:20} {total:3}/400 {percent:6.2f}% {grade}")
    passed += min(marks) >= 40

names = tuple(name for roll, name, marks in ranking)
print("Topper:", names[0], "Lowest scorer:", names[-1])
print("Passing all subjects:", passed)
print("Ranked names:", names)
for j in range(4):
    average = sum(marks[j] for _, _, marks in students) / len(students)
    print(f"Subject {j+1} average: {average:.2f}")
