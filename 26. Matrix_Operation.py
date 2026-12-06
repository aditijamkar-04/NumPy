
# ============================================================
# MATRIX OPERATIONS
# ============================================================
import numpy as np
# Matrix:
# A matrix is a rectangular arrangement of numbers.
#
# A matrix is not generally a scalar or a vector.
#
# Special cases:
# 1. A 1 x 1 matrix contains one scalar value.
# 2. A 1 x n or n x 1 matrix can represent a vector.
#
# Magnitude of a vector:
#
# |v| = sqrt(x1^2 + x2^2 + ... + xn^2)
#
# Unit vector:
#
# Unit vector = v / |v|
#
# Example:
# v = [3, 4]
# Magnitude = 5
# Unit vector = [0.6, 0.8]

vector = np.array([3, 4])

magnitude = np.linalg.norm(vector)

unit_vector = vector / magnitude

print("\nVector:")
print(vector)

print("Magnitude:")
print(magnitude)

print("Unit Vector:")
print(unit_vector)


# ------------------------------------------------------------
# MATRIX DOT PRODUCT
# ------------------------------------------------------------

m1 = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

m2 = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("\nMatrix 1:")
print(m1)

print("\nMatrix 2:")
print(m2)

# Matrix multiplication:
# Number of columns in the first matrix must equal
# the number of rows in the second matrix.

matrix_product = m1.dot(m2)

print("\nMatrix Multiplication Using dot():")
print(matrix_product)

# The @ operator also performs matrix multiplication.

print("\nMatrix Multiplication Using @:")
print(m1 @ m2)


# ------------------------------------------------------------
# MATRIX ADDITION
# ------------------------------------------------------------

# Matrices with the same shape can be added element-wise.

print("\nMatrix Addition:")
print(m1 + m2)

