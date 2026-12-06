
# ------------------------------------------------------------
# BROADCASTING
# ------------------------------------------------------------
import numpy as np
# Broadcasting allows NumPy to perform operations
# on arrays with compatible shapes.
#
# Example:
# Matrix shape = (3, 3)
# Vector shape = (3,)
#
# The vector is applied to each row.

aa1 = np.array([1, 2, 3])

print("\nMatrix + Vector Broadcasting:")
print(m1 + aa1)

print("\nMatrix * Vector Broadcasting:")
print(m1 * aa1)

# Incompatible example:
# m1 has shape (3, 3).
# aa2 has shape (4,).
#
# These shapes are incompatible for element-wise
# broadcasting.
#
# Uncomment to see the error:
#
# aa2 = np.array([1, 2, 3, 4])
# print(m1 * aa2)


# ============================================================
# DETERMINANT, INVERSE AND MATRIX RANK
# ============================================================

# Determinant:
# np.linalg.det() calculates the determinant of a square matrix.
#
# If det(A) = 0:
# Matrix is singular.
#
# If det(A) != 0:
# Matrix is non-singular.
#
# A singular matrix does not have an ordinary inverse.

print("\nDeterminant of m1:")
print(np.linalg.det(m1))

# m1 is singular because its rows are linearly dependent.
# Therefore, its inverse does not exist.

# Use a non-singular matrix to demonstrate inverse.

invertible_matrix = np.array([
    [1, 2],
    [3, 4]
])

print("\nNon-Singular Matrix:")
print(invertible_matrix)

print("\nDeterminant:")
print(np.linalg.det(invertible_matrix))

# np.linalg.inv() calculates the inverse of a non-singular
# square matrix.

inverse_matrix = np.linalg.inv(invertible_matrix)

print("\nInverse Matrix:")
print(inverse_matrix)

# Verify:
# A multiplied by its inverse should be approximately
# equal to the identity matrix.

print("\nMatrix multiplied by its Inverse:")
print(invertible_matrix @ inverse_matrix)


# ------------------------------------------------------------
# MATRIX RANK
# ------------------------------------------------------------

# Matrix rank is the number of linearly independent rows
# or columns in a matrix.

print("\nRank of m1:")
print(np.linalg.matrix_rank(m1))
