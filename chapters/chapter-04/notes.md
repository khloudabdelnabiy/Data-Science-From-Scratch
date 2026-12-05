
# Chapter 04 — Linear Algebra

## 1. What Is Linear Algebra?

Linear Algebra is a branch of mathematics that studies vectors,
matrices, and linear transformations.

In Data Science, it helps us represent and manipulate numerical data.

Examples:

- A customer's financial information can be represented as a vector.
- A dataset containing many customers can be represented as a matrix.
- Machine Learning models use vector and matrix operations to
  calculate predictions.

---

## 2. Vectors

A vector is an ordered collection of numerical values.

Example:

```python
customer = [25, 5000, 3]
```

This vector might represent:

- Age = 25
- Monthly Income = 5000
- Number of Loans = 3

Mathematically:

\[
v = [25, 5000, 3]
\]

The number of elements is called the dimension of the vector.

This vector has 3 dimensions.

---

## 3. Vector Addition

Two vectors can be added if they have the same dimensions.

Example:

\[
a = [1, 2, 3]
\]

\[
b = [4, 5, 6]
\]

\[
a+b = [5, 7, 9]
\]

Python:

```python
def vector_add(v, w):
    return [v_i + w_i for v_i, w_i in zip(v, w)]
```

---

## 4. Vector Subtraction

Subtract corresponding elements.

\[
a-b = [-3, -3, -3]
\]

Python:

```python
def vector_subtract(v, w):
    return [v_i - w_i for v_i, w_i in zip(v, w)]
```

---

## 5. Scalar Multiplication

A scalar is a single number.

Scalar multiplication means multiplying every vector element by
the same number.

\[
3[1,2,3] = [3,6,9]
\]

Python:

```python
def scalar_multiply(c, v):
    return [c * v_i for v_i in v]
```

---

## 6. Vector Mean

The mean of multiple vectors is calculated by adding them
and dividing by the number of vectors.

Example:

\[
v_1 = [2,4]
\]

\[
v_2 = [4,6]
\]

\[
Mean = [3,5]
\]

Python:

```python
def vector_mean(vectors):
    n = len(vectors)

    return scalar_multiply(
        1 / n,
        vector_sum(vectors)
    )
```

---

## 7. Dot Product

The dot product multiplies corresponding elements and then
adds the results.

Example:

\[
a = [1,2,3]
\]

\[
b = [4,5,6]
\]

\[
a \cdot b = 1(4)+2(5)+3(6)
\]

\[
= 4+10+18 = 32
\]

Python:

```python
def dot(v, w):
    return sum(v_i * w_i for v_i, w_i in zip(v, w))
```

### Why Is It Important?

The dot product is used in:

- Linear Regression
- Neural Networks
- Similarity calculations
- Weighted sums

For example, a linear model can calculate a prediction using:

\[
\hat{y} = w \cdot x + b
\]

Where:

- x = input features
- w = model weights
- b = bias
- y_hat = predicted value

---

## 8. Magnitude of a Vector

Magnitude means the length of a vector.

For:

\[
v = [3,4]
\]

\[
|v| = \sqrt{3^2+4^2}
\]

\[
|v| = 5
\]

Python:

```python
import math

def magnitude(v):
    return math.sqrt(sum_of_squares(v))
```

---

## 9. Euclidean Distance

Distance measures how far two vectors are from each other.

\[
d(a,b) = \sqrt{\sum_i(a_i-b_i)^2}
\]

Example:

\[
a = [1,2]
\]

\[
b = [4,6]
\]

\[
d(a,b) = \sqrt{3^2+4^2}=5
\]

Python:

```python
def distance(v, w):
    return magnitude(vector_subtract(v, w))
```

### Data Science Application

K-Nearest Neighbors (KNN) uses distance to identify
the closest observations.

---

## 10. Matrices

A matrix is a rectangular collection of numbers organized
into rows and columns.

Example:

\[
A =
\begin{bmatrix}
1 & 2 & 3 \\
4 & 5 & 6
\end{bmatrix}
\]

Python:

```python
A = [
    [1, 2, 3],
    [4, 5, 6]
]
```

This matrix has:

- 2 rows
- 3 columns
- Shape = (2, 3)

---

## 11. Matrix Shape

The shape tells us the number of rows and columns.

```python
def shape(A):
    num_rows = len(A)
    num_cols = len(A[0]) if A else 0

    return num_rows, num_cols
```

---

## 12. Matrix Rows and Columns

Access a row:

```python
def get_row(A, i):
    return A[i]
```

Access a column:

```python
def get_column(A, j):
    return [row[j] for row in A]
```

Example:

```python
A = [
    [1, 2, 3],
    [4, 5, 6]
]

print(get_row(A, 0))
print(get_column(A, 1))
```

Output:

```text
[1, 2, 3]
[2, 5]
```

---

## 13. Matrix Representation in Data Science

Imagine a small customer dataset:

| Age | Income | Loans |
|---:|---:|---:|
| 25 | 5000 | 1 |
| 30 | 7000 | 2 |
| 40 | 9000 | 3 |

It can be represented as:

\[
X =
\begin{bmatrix}
25 & 5000 & 1 \\
30 & 7000 & 2 \\
40 & 9000 & 3
\end{bmatrix}
\]

- Rows represent observations.
- Columns represent features.
- Each row is a vector.
- The complete dataset is a matrix.

---

## Chapter Summary

Linear Algebra provides the mathematical foundation for
representing and manipulating numerical data.

The most important concepts in this chapter are:

- Vectors
- Vector operations
- Dot product
- Magnitude
- Distance
- Matrices
- Matrix dimensions
