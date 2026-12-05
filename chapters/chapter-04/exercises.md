
# Chapter 04 — Exercises

## Exercise 1: Vector Addition

Create two vectors:

```python
v = [2, 4, 6]
w = [1, 3, 5]
```

Implement a function called `vector_add` that returns their sum.

Expected output:

```text
[3, 7, 11]
```

---

## Exercise 2: Vector Subtraction

Implement `vector_subtract`.

Use:

```python
v = [10, 20, 30]
w = [1, 2, 3]
```

Expected output:

```text
[9, 18, 27]
```

---

## Exercise 3: Scalar Multiplication

Write a function that multiplies every element of a vector
by a scalar.

Use:

```python
v = [2, 4, 6]
scalar = 5
```

Expected output:

```text
[10, 20, 30]
```

---

## Exercise 4: Dot Product

Implement the dot product manually.

Use:

```python
v = [2, 3, 4]
w = [1, 5, 2]
```

Calculate the expected result by hand before running your code.

---

## Exercise 5: Magnitude

Implement a function that calculates the magnitude of a vector.

Use:

```python
v = [3, 4]
```

Expected output:

```text
5.0
```

---

## Exercise 6: Euclidean Distance

Implement a function that calculates the Euclidean distance
between two vectors.

Use:

```python
v = [1, 2]
w = [4, 6]
```

Expected output:

```text
5.0
```

---

## Exercise 7: Vector Mean

Create three vectors:

```python
v1 = [2, 4]
v2 = [4, 6]
v3 = [6, 8]
```

Calculate their vector mean.

Expected output:

```text
[4.0, 6.0]
```

---

## Exercise 8: Matrix Shape

Create this matrix:

```python
A = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

Implement `shape(A)`.

Expected output:

```text
(3, 3)
```

---

## Exercise 9: Extract Rows and Columns

Using the previous matrix:

1. Extract the first row.
2. Extract the second column.
3. Extract the last row.

Expected outputs:

```text
[1, 2, 3]
[2, 5, 8]
[7, 8, 9]
```

---

## Exercise 10: Create a Matrix

Use `make_matrix` to create a 3 × 3 matrix.

The value at position `(i, j)` should be:

```python
i + j
```

Expected output:

```text
[
    [0, 1, 2],
    [1, 2, 3],
    [2, 3, 4]
]
```

---

## Exercise 11: Banking Application

Represent three customers using vectors.

Each vector contains:

```text
[Age, Monthly Income, Number of Loans]
```

Example:

```python
customers = [
    [25, 5000, 1],
    [30, 7000, 2],
    [40, 9000, 3]
]
```

Tasks:

1. Calculate the shape of the customer matrix.
2. Extract the income column.
3. Calculate the average income.
4. Extract the second customer's information.
5. Calculate the Euclidean distance between the first
   and second customers.

**Reflection:** Why might the income feature dominate the
Euclidean distance in this example?

---

## Exercise 12: Understanding Dot Product

Suppose a simple prediction model has:

```python
weights = [0.5, 0.2, 0.3]
features = [100, 200, 50]
bias = 10
```

Tasks:

1. Calculate the dot product.
2. Add the bias.
3. Explain the role of weights.
4. Explain why the feature scales matter.

Formula:

```text
prediction = dot(weights, features) + bias
```
