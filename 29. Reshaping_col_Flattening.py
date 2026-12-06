
# ============================================================
# RESHAPING
# ============================================================
import numpy as np
# Syntax:
# array.reshape(new_shape)
#
# Important rule:
# Number of elements before reshaping must equal
# number of elements after reshaping.

a = np.array([
    [34, 56, 78],
    [15, 19, 22],
    [1, 2, 3]
])

print("\nOriginal Matrix:")
print(a)

print("\nFlattened Matrix:")
print(a.flatten())


# Flattening a 3D array.

a2 = np.array([
    [[0, 1], [3, 4]],
    [[5, 6], [7, 8]]
])

print("\nOriginal 3D Array:")
print(a2)

print("\nFlattened 3D Array:")
print(a2.flatten())


# ============================================================
#  COLUMN-WISE FLATTENING
# ============================================================

# Default flattening uses row-major order.
# order='F' performs column-major flattening.

def col_flattening(matrix):

    matrix = np.array(matrix)

    return matrix.flatten(order="F")


matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("\nOriginal Matrix:")
print(matrix)

print("\nColumn-wise Flattening:")
print(col_flattening(matrix))


# ============================================================
#  RESHAPING ONE-DIMENSIONAL ARRAYS
# ============================================================

a = np.array([
    0, 0, 0, 0, 0, 1,
    1, 0, 0, 0, 1, 1
])

print("\nOriginal Array:")
print(a)

print("\nOriginal Shape:")
print(a.shape)


# 12 rows and 1 column.

print("\nReshape to (12, 1):")
print(a.reshape(12, 1))


# 1 row and 12 columns.

a1 = a.reshape(1, 12)

print("\nReshape to (1, 12):")
print(a1)

print("\nShape:")
print(a1.shape)


# Different valid shapes.

print("\nReshape to (3, 4):")
print(a.reshape(3, 4))

print("\nReshape to (2, 2, 3):")
print(a.reshape(2, 2, 3))

print("\nReshape to (1, 1, 12):")
print(a.reshape(1, 1, 12))

print("\nReshape to (3, 2, 2):")
print(a.reshape(3, 2, 2))

print("\nReshape to (1, 1, 1, 1, 1, 1, 1, 12):")
print(a.reshape(1, 1, 1, 1, 1, 1, 1, 12))


# Invalid example:
# The original array has 12 elements.
# A shape of (3, 4, 4) requires 48 elements.
#
# Uncomment to see the error:
#
# print(a.reshape(3, 4, 4))

