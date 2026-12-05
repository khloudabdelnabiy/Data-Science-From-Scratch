
"""
Chapter 04 - Linear Algebra
Exercise Solutions

Book:
Data Science from Scratch
Joel Grus - Second Edition
"""

import math


# =========================================================
# Exercise 1: Vector Addition
# =========================================================

def exercise_1():

    v = [2, 4, 6]
    w = [1, 3, 5]

    def vector_add(v, w):
        assert len(v) == len(w)

        return [
            v_i + w_i
            for v_i, w_i in zip(v, w)
        ]

    result = vector_add(v, w)

    print("Exercise 1:", result)


# =========================================================
# Exercise 2: Vector Subtraction
# =========================================================

def exercise_2():

    v = [10, 20, 30]
    w = [1, 2, 3]

    def vector_subtract(v, w):
        assert len(v) == len(w)

        return [
            v_i - w_i
            for v_i, w_i in zip(v, w)
        ]

    result = vector_subtract(v, w)

    print("Exercise 2:", result)


# =========================================================
# Exercise 3: Scalar Multiplication
# =========================================================

def exercise_3():

    v = [2, 4, 6]
    scalar = 5

    def scalar_multiply(c, v):
        return [
            c * v_i
            for v_i in v
        ]

    result = scalar_multiply(scalar, v)

    print("Exercise 3:", result)


# =========================================================
# Exercise 4: Dot Product
# =========================================================

def exercise_4():

    v = [2, 3, 4]
    w = [1, 5, 2]

    def dot(v, w):
        assert len(v) == len(w)

        return sum(
            v_i * w_i
            for v_i, w_i in zip(v, w)
        )

    result = dot(v, w)

    print("Exercise 4:", result)


# =========================================================
# Exercise 5: Vector Magnitude
# =========================================================

def exercise_5():

    v = [3, 4]

    def magnitude(v):
        return math.sqrt(
            sum(value ** 2 for value in v)
        )

    result = magnitude(v)

    print("Exercise 5:", result)


# =========================================================
# Exercise 6: Euclidean Distance
# =========================================================

def exercise_6():

    v = [1, 2]
    w = [4, 6]

    def distance(v, w):
        assert len(v) == len(w)

        squared_distance = sum(
            (v_i - w_i) ** 2
            for v_i, w_i in zip(v, w)
        )

        return math.sqrt(squared_distance)

    result = distance(v, w)

    print("Exercise 6:", result)


# =========================================================
# Exercise 7: Vector Mean
# =========================================================

def exercise_7():

    v1 = [2, 4]
    v2 = [4, 6]
    v3 = [6, 8]

    vectors = [v1, v2, v3]

    def vector_mean(vectors):

        assert len(vectors) > 0

        num_vectors = len(vectors)
        num_dimensions = len(vectors[0])

        assert all(
            len(v) == num_dimensions
            for v in vectors
        )

        return [
            sum(vector[i] for vector in vectors) / num_vectors
            for i in range(num_dimensions)
        ]

    result = vector_mean(vectors)

    print("Exercise 7:", result)


# =========================================================
# Exercise 8: Matrix Shape
# =========================================================

def exercise_8():

    A = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    def shape(A):

        if len(A) == 0:
            return (0, 0)

        num_rows = len(A)
        num_cols = len(A[0])

        assert all(
            len(row) == num_cols
            for row in A
        )

        return (num_rows, num_cols)

    result = shape(A)

    print("Exercise 8:", result)


# =========================================================
# Exercise 9: Extract Rows and Columns
# =========================================================

def exercise_9():

    A = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    def get_row(A, i):
        return A[i]

    def get_column(A, j):
        return [
            row[j]
            for row in A
        ]

    first_row = get_row(A, 0)
    second_column = get_column(A, 1)
    last_row = get_row(A, -1)

    print("Exercise 9:")
    print("First Row:", first_row)
    print("Second Column:", second_column)
    print("Last Row:", last_row)


# =========================================================
# Exercise 10: Create a Matrix
# =========================================================

def exercise_10():

    def make_matrix(num_rows, num_cols, entry_fn):

        return [
            [
                entry_fn(i, j)
                for j in range(num_cols)
            ]
            for i in range(num_rows)
        ]

    A = make_matrix(
        3,
        3,
        lambda i, j: i + j
    )

    print("Exercise 10:")

    for row in A:
        print(row)


# =========================================================
# Exercise 11: Banking Application
# =========================================================

def exercise_11():

    customers = [
        [25, 5000, 1],
        [30, 7000, 2],
        [40, 9000, 3]
    ]

    # 1. Matrix Shape

    def shape(A):
        if not A:
            return (0, 0)

        return len(A), len(A[0])

    matrix_shape = shape(customers)

    # 2. Extract Income Column

    def get_column(A, j):
        return [
            row[j]
            for row in A
        ]

    incomes = get_column(customers, 1)

    # 3. Average Income

    average_income = sum(incomes) / len(incomes)

    # 4. Second Customer

    second_customer = customers[1]

    # 5. Euclidean Distance

    def euclidean_distance(v, w):

        assert len(v) == len(w)

        squared_distance = sum(
            (v_i - w_i) ** 2
            for v_i, w_i in zip(v, w)
        )

        return math.sqrt(squared_distance)

    distance = euclidean_distance(
        customers[0],
        customers[1]
    )

    print("Exercise 11:")
    print("Matrix Shape:", matrix_shape)
    print("Income Column:", incomes)
    print("Average Income:", average_income)
    print("Second Customer:", second_customer)
    print("Distance:", distance)

    print("\nReflection:")
    print(
        "Income may dominate Euclidean distance because "
        "its numerical scale is much larger than age "
        "and number of loans."
    )


# =========================================================
# Exercise 12: Understanding Dot Product
# =========================================================

def exercise_12():

    weights = [0.5, 0.2, 0.3]
    features = [100, 200, 50]
    bias = 10

    # 1. Dot Product

    def dot(v, w):

        assert len(v) == len(w)

        return sum(
            v_i * w_i
            for v_i, w_i in zip(v, w)
        )

    dot_product = dot(weights, features)

    # 2. Add Bias

    prediction = dot_product + bias

    print("Exercise 12:")
    print("Dot Product:", dot_product)
    print("Prediction:", prediction)

    print("\nExplanation:")
    print("Weights represent the contribution of each feature.")
    print("Feature scales affect the numerical contribution.")
    print("Bias is an additional constant in the prediction.")


# =========================================================
# Main Function
# =========================================================

if __name__ == "__main__":

    print("=" * 50)
    print("CHAPTER 04 - LINEAR ALGEBRA SOLUTIONS")
    print("=" * 50)

    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    exercise_5()
    exercise_6()
    exercise_7()
    exercise_8()
    exercise_9()
    exercise_10()
    exercise_11()
    exercise_12()
