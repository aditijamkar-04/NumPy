# ============================================================
# CREATING NUMPY ARRAYS MANUALLY
# ============================================================

import numpy as np
# One-dimensional array

l1 = [10, 20, 30, 40, 50]

array1 = np.array(l1)

print("\nOne-Dimensional Array:")
print(array1)

print("Object Type:", type(array1))


# ============================================================
# ARRAYS WITH DIFFERENT DATA TYPES
# ============================================================

# Integer values

l1 = [10, 20, 30, 40, 50]

array1 = np.array(l1)

print("\nInteger Array:")
print(array1)

print(type(array1))


# Float conversion

l1 = [10, 20.40, 30, 40, 50]

array1 = np.array(l1)

print("\nArray with Float Values:")
print(array1)


# Explicit float conversion

l1 = [10, 20, 30, 40, 50]

array1 = np.array(l1, dtype=float)

print("\nArray with Explicit Float Data Type:")
print(array1)


# String conversion

l1 = [10, 20, 30, 40, 50]

array1 = np.array(l1, dtype="U32")

print("\nArray with String Data Type:")
print(array1)


# Mixed integer and string values

l1 = [10, "h", 30, 40, 50]

array1 = np.array(l1)

print("\nMixed String and Integer Array:")
print(array1)


# ============================================================
# TWO-DIMENSIONAL ARRAY CREATION
# ============================================================

l1 = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

array1 = np.array(l1)

print("\nTwo-Dimensional Array:")
print(array1)


# ============================================================
# ARANGE()
# ============================================================

# np.arange(start, stop, step)
#
# Generates values within the given range.
# The stop value is excluded.

a1 = np.arange(1, 8)

print("\nArray Using arange():")
print(a1)


# ============================================================
# RESHAPE()
# ============================================================

# reshape() changes the shape of an array.
# The total number of elements must remain the same.

a1 = np.arange(11, 17).reshape((2, 3))

print("\nReshaped Array (2 Rows, 3 Columns):")
print(a1)


a1 = np.arange(11, 17).reshape((3, 2))

print("\nReshaped Array (3 Rows, 2 Columns):")
print(a1)


# The following operations are invalid:
#
# np.arange(11, 17).reshape((3, 3))
# Error: 6 elements cannot be reshaped into 9 positions.
#
# np.arange(11, 17).reshape((2, 2))
# Error: 6 elements cannot be reshaped into 4 positions.
#
# Always ensure:
# Original number of elements = New number of elements.


# ============================================================
# ZEROS()
# ============================================================

# np.zeros() creates an array filled with zeros.

a1 = np.zeros(4)

print("\nArray of Four Zeros:")
print(a1)


a1 = np.zeros((4, 2))

print("\n2D Array of Zeros:")
print(a1)


# ============================================================
# ONES()
# ============================================================

# np.ones() creates an array filled with ones.

a1 = np.ones(4)

print("\nArray of Four Ones:")
print(a1)
