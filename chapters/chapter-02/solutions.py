# Read the description of the exercise and implement your solution below. You can run your code by clicking the "Run" button above.

# Exercise 1 solution:

def calculate_mean(numbers):

    if len(numbers) == 0:
        return None

    total = 0

    for i in numbers:
        total += i

    count = len(numbers)

    average = total / count

    return average


result = calculate_mean([10, 20, 30, 40])

print(result)

# ============================================================
# Data Science from Scratch
# Chapter 02: Exercise Solutions
# Exercises 2 - 12
# ============================================================

from collections import Counter, defaultdict
import re


# ============================================================
# EXERCISE 2: DICTIONARIES
# ============================================================

customer = {
    "customer_id": 101,
    "name": "Ahmed",
    "age": 28,
    "balance": 5000
}

# 1. Print customer name
print("\nExercise 2")

print("Customer name:", customer["name"])

# 2. Update balance
customer["balance"] = 7500

# 3. Add account type
customer["account_type"] = "Savings"

# 4. Print all keys and values
for key, value in customer.items():
    print(key, ":", value)


# ============================================================
# EXERCISE 3: COUNTER
# ============================================================

transactions = [
    "deposit",
    "withdrawal",
    "deposit",
    "transfer",
    "deposit",
    "withdrawal"
]

print("\nExercise 3")

# Count transaction types
transaction_counts = Counter(transactions)

print("Transaction counts:", transaction_counts)

# Most frequent transaction
most_frequent = transaction_counts.most_common(1)

print("Most frequent:", most_frequent)

# Two most frequent transaction types
top_two = transaction_counts.most_common(2)

print("Top two:", top_two)


# ============================================================
# EXERCISE 4: SETS
# ============================================================

bank_a = {"Ahmed", "Sara", "Mona", "Ali"}
bank_b = {"Sara", "Ali", "Omar", "Nour"}

print("\nExercise 4")

# 1. Shared customers
shared_customers = bank_a & bank_b

print("Shared customers:", shared_customers)

# 2. All unique customers
all_customers = bank_a | bank_b

print("All customers:", all_customers)

# 3. Customers in bank A but not bank B
only_bank_a = bank_a - bank_b

print("Only in bank A:", only_bank_a)


# ============================================================
# EXERCISE 5: CONTROL FLOW
# ============================================================

def classify_income(income: float) -> str:

    if income >= 20000:
        return "High Income"

    elif income >= 10000:
        return "Medium Income"

    else:
        return "Low Income"


print("\nExercise 5")

print(classify_income(25000))
print(classify_income(15000))
print(classify_income(7000))


# ============================================================
# EXERCISE 6: LIST COMPREHENSIONS
# ============================================================

transactions = [100, 250, 80, 400, 150, 50]

print("\nExercise 6")

# 1. Transactions above 100
above_100 = [
    amount
    for amount in transactions
    if amount > 100
]

print("Above 100:", above_100)

# 2. Square of every transaction
squared_transactions = [
    amount ** 2
    for amount in transactions
]

print("Squared:", squared_transactions)

# 3. Multiply each transaction by 1.14
transactions_with_tax = [
    amount * 1.14
    for amount in transactions
]

print("With tax:", transactions_with_tax)


# ============================================================
# EXERCISE 7: SORTING
# ============================================================

customers = [
    {"name": "Ahmed", "balance": 5000},
    {"name": "Sara", "balance": 12000},
    {"name": "Mona", "balance": 8000}
]

print("\nExercise 7")

# Ascending order
ascending_customers = sorted(
    customers,
    key=lambda customer: customer["balance"]
)

print("Ascending:")

for customer in ascending_customers:
    print(customer)

# Descending order
descending_customers = sorted(
    customers,
    key=lambda customer: customer["balance"],
    reverse=True
)

print("Descending:")

for customer in descending_customers:
    print(customer)


# ============================================================
# EXERCISE 8: OBJECT-ORIENTED PROGRAMMING
# ============================================================

class BankAccount:

    def __init__(self, owner: str, balance: float = 0):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative")

        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float):

        if amount <= 0:
            raise ValueError("Deposit must be positive")

        self.balance += amount

    def withdraw(self, amount: float):

        if amount <= 0:
            raise ValueError("Withdrawal must be positive")

        if amount > self.balance:
            raise ValueError("Insufficient balance")

        self.balance -= amount

    def get_balance(self) -> float:
        return self.balance


print("\nExercise 8")

account = BankAccount("Ahmed", 1000)

account.deposit(500)
account.withdraw(200)

print("Owner:", account.owner)
print("Current balance:", account.get_balance())


# ============================================================
# EXERCISE 9: GENERATORS
# ============================================================

def generate_even_numbers(limit: int):

    for number in range(0, limit, 2):
        yield number


print("\nExercise 9")

even_numbers = list(generate_even_numbers(10))

print("Even numbers:", even_numbers)


# ============================================================
# EXERCISE 10: REGULAR EXPRESSIONS
# ============================================================

text = """
Contact: ahmed@gmail.com
Support: support@bank.org
Invalid: user@com
"""

print("\nExercise 10")

# Extract email addresses with a basic email pattern
email_pattern = r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b"

emails = re.findall(email_pattern, text)

print("Valid-looking emails:", emails)


# ============================================================
# EXERCISE 11: TYPE ANNOTATIONS
# ============================================================

def calculate_total(
    prices: list[float],
    tax_rate: float
) -> float:

    if not 0 <= tax_rate:
        raise ValueError("Tax rate cannot be negative")

    subtotal = sum(prices)

    tax = subtotal * tax_rate

    total = subtotal + tax

    return total


print("\nExercise 11")

prices = [100.0, 200.0, 300.0]

final_amount = calculate_total(prices, 0.14)

print("Final amount:", final_amount)


# ============================================================
# EXERCISE 12: MINI DATA SCIENCE CHALLENGE
# ============================================================

transactions = [
    {"customer": "Ahmed", "amount": 500, "type": "deposit"},
    {"customer": "Sara", "amount": 200, "type": "withdrawal"},
    {"customer": "Ahmed", "amount": 300, "type": "deposit"},
    {"customer": "Mona", "amount": 700, "type": "deposit"},
    {"customer": "Sara", "amount": 100, "type": "withdrawal"},
]

print("\nExercise 12")

# 1. Calculate total transaction amount

total_amount = sum(
    transaction["amount"]
    for transaction in transactions
)

print("Total transaction amount:", total_amount)


# 2. Count transaction types

transaction_types = Counter(
    transaction["type"]
    for transaction in transactions
)

print("Transaction types:", transaction_types)


# 3. Calculate total amount per customer

customer_totals = defaultdict(float)

for transaction in transactions:

    customer = transaction["customer"]
    amount = transaction["amount"]

    customer_totals[customer] += amount


print("Customer totals:")

for customer, total in customer_totals.items():
    print(customer, ":", total)


# 4. Find customer with highest total

highest_customer = max(
    customer_totals,
    key=customer_totals.get
)

print("Highest customer:", highest_customer)
print("Highest total:", customer_totals[highest_customer])


# 5. Sort customers by total amount

sorted_customer_totals = sorted(
    customer_totals.items(),
    key=lambda item: item[1],
    reverse=True
)

print("Sorted customer totals:")

for customer, total in sorted_customer_totals:
    print(customer, ":", total)


print("\nAll exercises completed successfully!")
