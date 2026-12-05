
"""
Chapter 04 - Linear Algebra
Data Science from Scratch

Implementing vectors and matrices using pure Python.
"""

import math


# =========================================================
# 1. Vector Addition
# =========================================================

def vector_add(v, w):
    assert len(v) == len(w), "Vectors must have the same dimension"

    return [
        v_i + w_i
        for v_i, w_i in zip(v, w)
    ]


# =========================================================
# 2. Vector Subtraction
# =========================================================

def vector_subtract(v, w):
    assert len(v) == len(w), "Vectors must have the same dimension"

    return [
        v_i - w_i
        for v_i, w_i in zip(v, w)
    ]


# =========================================================
# 3. Vector Sum
# =========================================================

def vector_sum(vectors):
    assert len(vectors) > 0, "At least one vector is required"

    result = vectors[0]

    for vector in vectors[1:]:
        result = vector_add(result, vector)

    return result


# =========================================================
# 4. Scalar Multiplication
# =========================================================

def scalar_multiply(c, v):
    return [
        c * v_i
        for v_i in v
    ]


# =========================================================
# 5. Vector Mean
# =========================================================

def vector_mean(vectors):
    assert len(vectors) > 0, "At least one vector is required"

    n = len(vectors)

    return scalar_multiply(
        1 / n,
        vector_sum(vectors)
    )


# =========================================================
# 6. Dot Product
# =========================================================

def dot(v, w):
    assert len(v) == len(w), "Vectors must have the same dimension"

    return sum(
        v_i * w_i
        for v_i, w_i in zip(v, w)
    )


# =========================================================
# 7. Sum of Squares
# =========================================================

def sum_of_squares(v):
    return dot(v, v)


# =========================================================
# 8. Magnitude
# =========================================================

def magnitude(v):
    return math.sqrt(sum_of_squares(v))


# =========================================================
# 9. Squared Distance
# =========================================================

def squared_distance(v, w):
    return sum_of_squares(vector_subtract(v, w))


# =========================================================
# 10. Euclidean Distance
# =========================================================

def distance(v, w):
    return math.sqrt(squared_distance(v, w))


# =========================================================
# 11. Matrix Shape
# =========================================================

def shape(A):
    num_rows = len(A)

    if num_rows == 0:
        return 0, 0

    num_cols = len(A[0])

    assert all(len(row) == num_cols for row in A), \
        "All matrix rows must have the same length"

    return num_rows, num_cols


# =========================================================
# 12. Get Matrix Row
# =========================================================

def get_row(A, i):
    return A[i]


# =========================================================
# 13. Get Matrix Column
# =========================================================

def get_column(A, j):
    return [
        row[j]
        for row in A
    ]


# =========================================================
# 14. Create Matrix
# =========================================================

def make_matrix(num_rows, num_cols, entry_fn):
    return [
        [
            entry_fn(i, j)
            for j in range(num_cols)
        ]
        for i in range(num_rows)
    ]


# =========================================================
# 15. Example: Customer Dataset
# =========================================================

def customer_data_example():

    customers = [
        [25, 5000, 1],
        [30, 7000, 2],
        [40, 9000, 3]
    ]

    print("\nCUSTOMER DATASET")

    print("Matrix:", customers)
    print("Shape:", shape(customers))

    print("First Customer:", get_row(customers, 0))
    print("Income Column:", get_column(customers, 1))


# =========================================================
# 16. Main Function
# =========================================================

if __name__ == "__main__":

    v = [1, 2, 3]
    w = [4, 5, 6]

    print("VECTOR OPERATIONS")

    print("Vector Addition:", vector_add(v, w))
    print("Vector Subtraction:", vector_subtract(v, w))
    print("Vector Sum:", vector_sum([v, w]))
    print("Scalar Multiplication:", scalar_multiply(3, v))
    print("Vector Mean:", vector_mean([v, w]))

    print("\nDOT PRODUCT")

    print("Dot Product:", dot(v, w))

    print("\nVECTOR MAGNITUDE")

    print("Magnitude:", magnitude(v))

    print("\nDISTANCE")

    print("Squared Distance:", squared_distance(v, w))
    print("Euclidean Distance:", distance(v, w))

    print("\nMATRIX OPERATIONS")

    A = [
        [1, 2, 3],
        [4, 5, 6]
    ]

    print("Matrix:", A)
    print("Shape:", shape(A))
    print("First Row:", get_row(A, 0))
    print("Second Column:", get_column(A, 1))

    print("\nCREATED MATRIX")

    identity_like = make_matrix(
        3,
        3,
        lambda i, j: 1 if i == j else 0
    )

    print(identity_like)

    customer_data_example()
