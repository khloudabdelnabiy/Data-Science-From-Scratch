
# Chapter 02 — Exercises
## A Crash Course in Python

These exercises are designed to practice Python fundamentals
through small Data Science scenarios.

---

## Exercise 1: Functions

**Goal:** Practice defining and calling functions.

Create a function called `calculate_mean` that:

1. Accepts a list of numbers.
2. Calculates the arithmetic mean.
3. Returns the result.
4. Handles an empty list safely.

Example:

```python
calculate_mean([10, 20, 30, 40])
# Expected: 25.0
```

**Hint:** Use `sum()` and `len()`.

---

## Exercise 2: Dictionaries

**Goal:** Understand dictionary operations.

Create a dictionary representing a bank customer:

- customer_id
- name
- age
- balance

Then:

1. Print the customer's name.
2. Update the balance.
3. Add a new key called `account_type`.
4. Print all dictionary keys and values.

---

## Exercise 3: Counter

**Goal:** Count repeated values.

Given:

```python
transactions = [
    "deposit",
    "withdrawal",
    "deposit",
    "transfer",
    "deposit",
    "withdrawal"
]
```

Use `Counter` to:

1. Count each transaction type.
2. Find the most frequent transaction.
3. Display the two most frequent transaction types.

---

## Exercise 4: Sets

**Goal:** Practice set operations.

Two banks have the following customers:

```python
bank_a = {"Ahmed", "Sara", "Mona", "Ali"}
bank_b = {"Sara", "Ali", "Omar", "Nour"}
```

Find:

1. Customers shared by both banks.
2. All unique customers.
3. Customers who exist in bank A but not bank B.

---

## Exercise 5: Control Flow

**Goal:** Apply conditional statements.

Create a function that classifies a loan applicant:

- Income >= 20000: High Income
- Income >= 10000: Medium Income
- Otherwise: Low Income

Test it with at least three values.

---

## Exercise 6: List Comprehensions

**Goal:** Transform and filter data.

Given:

```python
transactions = [100, 250, 80, 400, 150, 50]
```

Create:

1. A list containing only transactions above 100.
2. A list containing the square of every transaction.
3. A list containing transactions multiplied by 1.14.

---

## Exercise 7: Sorting

**Goal:** Sort structured data.

Given:

```python
customers = [
    {"name": "Ahmed", "balance": 5000},
    {"name": "Sara", "balance": 12000},
    {"name": "Mona", "balance": 8000}
]
```

Sort customers by balance:

1. Ascending.
2. Descending.

---

## Exercise 8: Object-Oriented Programming

**Goal:** Create a reusable class.

Create a class called `BankAccount`.

It should have:

- owner
- balance

Methods:

1. `deposit(amount)`
2. `withdraw(amount)`
3. `get_balance()`

Add validation to prevent negative deposits and withdrawals
that exceed the available balance.

---

## Exercise 9: Generators

**Goal:** Understand lazy iteration.

Create a generator that yields even numbers from 0 up to
a specified limit.

Example:

```python
list(generate_even_numbers(10))
# Expected: [0, 2, 4, 6, 8]
```

---

## Exercise 10: Regular Expressions

**Goal:** Extract information from text.

Given:

```python
text = """
Contact: ahmed@gmail.com
Support: support@bank.org
Invalid: user@com
"""
```

Extract valid email addresses using `re`.

---

## Exercise 11: Type Annotations

**Goal:** Write readable and documented functions.

Create a function:

```python
def calculate_total(
    prices: list[float],
    tax_rate: float
) -> float:
    pass
```

It should:

1. Calculate the total prices.
2. Add the tax.
3. Return the final amount.

---

## Exercise 12: Mini Data Science Challenge

**Goal:** Combine multiple Python concepts.

You are given:

```python
transactions = [
    {"customer": "Ahmed", "amount": 500, "type": "deposit"},
    {"customer": "Sara", "amount": 200, "type": "withdrawal"},
    {"customer": "Ahmed", "amount": 300, "type": "deposit"},
    {"customer": "Mona", "amount": 700, "type": "deposit"},
    {"customer": "Sara", "amount": 100, "type": "withdrawal"},
]
```

Build a small analysis program that:

1. Calculates total transaction amount.
2. Counts transaction types.
3. Calculates total amount per customer.
4. Finds the customer with the highest total.
5. Sorts customers by their total amounts.

Use functions, dictionaries, loops, and `Counter`.

---

## Reflection Questions

1. When should we use a list instead of a tuple?
2. What is the difference between a list and a set?
3. Why is `defaultdict` useful?
4. What is the difference between an iterable and a generator?
5. Why do we use type annotations?
6. How can dictionaries help us represent real-world datasets?
