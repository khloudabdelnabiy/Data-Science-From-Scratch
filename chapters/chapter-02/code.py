
# ============================================================
# Data Science from Scratch
# Chapter 02: A Crash Course in Python
# Practical Examples and Exercises
# ============================================================

# ============================================================
# 1. THE ZEN OF PYTHON
# ============================================================

import this


# ============================================================
# 2. MODULES
# ============================================================

import math
import random
import re
from collections import Counter, defaultdict
from datetime import date


print("\n--- MODULES ---")

print(math.sqrt(25))
print(math.pi)


# ============================================================
# 3. FUNCTIONS
# ============================================================

def greet(name):
    """Return a greeting message."""
    return f"Hello, {name}!"


def add_numbers(a, b):
    return a + b


print("\n--- FUNCTIONS ---")

print(greet("Data Scientist"))
print(add_numbers(10, 20))


# Function with default argument
def power(number, exponent=2):
    return number ** exponent


print(power(5))
print(power(5, 3))


# ============================================================
# 4. STRINGS
# ============================================================

print("\n--- STRINGS ---")

text = "Data Science with Python"

print(text.lower())
print(text.upper())
print(text.replace("Python", "Machine Learning"))
print(text.split())

# String formatting
name = "Sara"
score = 95

message = f"{name} achieved {score}%"
print(message)


# ============================================================
# 5. EXCEPTIONS
# ============================================================

print("\n--- EXCEPTIONS ---")

try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")


def safe_division(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None


print(safe_division(10, 2))
print(safe_division(10, 0))


# ============================================================
# 6. LISTS
# ============================================================

print("\n--- LISTS ---")

numbers = [10, 20, 30, 40, 50]

print(numbers[0])
print(numbers[-1])

numbers.append(60)
numbers.remove(20)

print(numbers)

print("Length:", len(numbers))
print("Sum:", sum(numbers))
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))


# List slicing
print(numbers[1:4])


# ============================================================
# 7. TUPLES
# ============================================================

print("\n--- TUPLES ---")

coordinates = (30.0444, 31.2357)

latitude, longitude = coordinates

print("Latitude:", latitude)
print("Longitude:", longitude)


# ============================================================
# 8. DICTIONARIES
# ============================================================

print("\n--- DICTIONARIES ---")

student = {
    "name": "Ahmed",
    "age": 24,
    "department": "Computer Science"
}

print(student["name"])

student["grade"] = 90

print(student)
print(student.keys())
print(student.values())
print(student.items())


# ============================================================
# 9. DEFAULTDICT
# ============================================================

print("\n--- DEFAULTDICT ---")

word_counts = defaultdict(int)

words = ["python", "data", "python", "AI", "data", "python"]

for word in words:
    word_counts[word] += 1

print(dict(word_counts))


# ============================================================
# 10. COUNTER
# ============================================================

print("\n--- COUNTER ---")

word_counter = Counter(words)

print(word_counter)
print(word_counter.most_common(2))


# ============================================================
# 11. SETS
# ============================================================

print("\n--- SETS ---")

python_students = {"Ahmed", "Sara", "Mona"}
ml_students = {"Sara", "Ali", "Mona"}

print("Union:", python_students | ml_students)
print("Intersection:", python_students & ml_students)
print("Difference:", python_students - ml_students)


# ============================================================
# 12. CONTROL FLOW
# ============================================================

print("\n--- CONTROL FLOW ---")

score = 85

if score >= 90:
    grade = "Excellent"
elif score >= 75:
    grade = "Very Good"
elif score >= 60:
    grade = "Good"
else:
    grade = "Needs Improvement"

print("Grade:", grade)


# For loop
for number in range(1, 6):
    print(number)


# While loop
counter = 0

while counter < 3:
    print("Counter:", counter)
    counter += 1


# ============================================================
# 13. TRUTHINESS
# ============================================================

print("\n--- TRUTHINESS ---")

values = [0, 1, "", "Python", [], [1, 2]]

for value in values:
    if value:
        print(value, "is truthy")
    else:
        print(repr(value), "is falsy")


# ============================================================
# 14. SORTING
# ============================================================

print("\n--- SORTING ---")

numbers = [5, 2, 9, 1, 7]

print(sorted(numbers))
print(sorted(numbers, reverse=True))


# Sort students by score
students = [
    {"name": "Ahmed", "score": 85},
    {"name": "Sara", "score": 95},
    {"name": "Mona", "score": 78}
]

sorted_students = sorted(
    students,
    key=lambda student: student["score"],
    reverse=True
)

print(sorted_students)


# ============================================================
# 15. LIST COMPREHENSIONS
# ============================================================

print("\n--- LIST COMPREHENSIONS ---")

numbers = [1, 2, 3, 4, 5, 6]

squares = [number ** 2 for number in numbers]

even_numbers = [
    number
    for number in numbers
    if number % 2 == 0
]

print("Squares:", squares)
print("Even numbers:", even_numbers)


# ============================================================
# 16. AUTOMATED TESTING AND ASSERT
# ============================================================

print("\n--- ASSERT ---")

def multiply(a, b):
    return a * b


assert multiply(2, 3) == 6
assert multiply(5, 0) == 0

print("All tests passed!")


# ============================================================
# 17. OBJECT-ORIENTED PROGRAMMING
# ============================================================

print("\n--- OOP ---")

class BankAccount:

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")

        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")

        if amount > self.balance:
            raise ValueError("Insufficient balance")

        self.balance -= amount

    def get_balance(self):
        return self.balance


account = BankAccount("Ahmed", 1000)

account.deposit(500)
account.withdraw(200)

print("Owner:", account.owner)
print("Balance:", account.get_balance())


# ============================================================
# 18. ITERABLES AND GENERATORS
# ============================================================

print("\n--- GENERATORS ---")

def generate_numbers(limit):
    for number in range(limit):
        yield number


for number in generate_numbers(5):
    print(number)


# ============================================================
# 19. RANDOMNESS
# ============================================================

print("\n--- RANDOMNESS ---")

random.seed(42)

print(random.random())
print(random.randint(1, 10))

names = ["Ahmed", "Sara", "Mona"]

print(random.choice(names))


# ============================================================
# 20. REGULAR EXPRESSIONS
# ============================================================

print("\n--- REGULAR EXPRESSIONS ---")

sentence = "Contact us at data@example.com or admin@test.org"

emails = re.findall(
    r"[\w.-]+@[\w.-]+\.\w+",
    sentence
)

print("Emails:", emails)


# ============================================================
# 21. FUNCTIONAL PROGRAMMING
# ============================================================

print("\n--- FUNCTIONAL PROGRAMMING ---")

numbers = [1, 2, 3, 4, 5]

# Lambda function
square = lambda x: x ** 2

squared_numbers = [square(number) for number in numbers]

print(squared_numbers)


# ============================================================
# 22. ZIP AND ARGUMENT UNPACKING
# ============================================================

print("\n--- ZIP ---")

names = ["Ahmed", "Sara", "Mona"]
scores = [85, 95, 78]

student_scores = list(zip(names, scores))

print(student_scores)

for name, score in student_scores:
    print(f"{name}: {score}")


# Argument unpacking
coordinates = (10, 20)

x, y = coordinates

print("X:", x)
print("Y:", y)


# ============================================================
# 23. ARGS AND KWARGS
# ============================================================

print("\n--- ARGS AND KWARGS ---")

def calculate_sum(*args):
    return sum(args)


def display_student(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")


print(calculate_sum(10, 20, 30, 40))

display_student(
    name="Ahmed",
    age=24,
    department="AI"
)


# ============================================================
# 24. TYPE ANNOTATIONS
# ============================================================

print("\n--- TYPE ANNOTATIONS ---")

def calculate_average(numbers: list[float]) -> float:
    if not numbers:
        raise ValueError("The list cannot be empty")

    return sum(numbers) / len(numbers)


grades = [80.0, 90.0, 85.0]

average = calculate_average(grades)

print("Average:", average)


# ============================================================
# 25. MINI DATA SCIENCE APPLICATION
# ============================================================

print("\n--- MINI DATA SCIENCE APPLICATION ---")

employees = [
    {"name": "Ahmed", "experience": 2, "salary": 8000},
    {"name": "Sara", "experience": 5, "salary": 15000},
    {"name": "Mona", "experience": 3, "salary": 11000},
    {"name": "Ali", "experience": 7, "salary": 20000},
    {"name": "Omar", "experience": 1, "salary": 6000}
]

# Average salary
salaries = [employee["salary"] for employee in employees]

average_salary = sum(salaries) / len(salaries)

print("Average Salary:", average_salary)


# Employees with salary above average
high_salary_employees = [
    employee["name"]
    for employee in employees
    if employee["salary"] > average_salary
]

print("Above Average Salary:", high_salary_employees)


# Sort employees by experience
employees_by_experience = sorted(
    employees,
    key=lambda employee: employee["experience"],
    reverse=True
)

print("Employees by Experience:")

for employee in employees_by_experience:
    print(employee["name"], employee["experience"])


# Count experience categories
experience_categories = defaultdict(list)

for employee in employees:
    if employee["experience"] < 3:
        category = "Junior"
    elif employee["experience"] < 6:
        category = "Mid-Level"
    else:
        category = "Senior"

    experience_categories[category].append(employee["name"])

print("Experience Categories:")

for category, employee_names in experience_categories.items():
    print(category, employee_names)


print("\nChapter 02 examples completed successfully!")
