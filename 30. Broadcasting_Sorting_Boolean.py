
# ============================================================
# BROADCASTING EXAMPLES
# ============================================================
import numpy as np
# Broadcasting rules:
#
# Compare dimensions from right to left.
#
# Two dimensions are compatible if:
# 1. They are equal.
# OR
# 2. One of them is 1.
#
# Missing dimensions are treated as 1.

a3 = np.arange(9).reshape(3, 3)

print("\nArray a3:")
print(a3)

a4 = np.arange(9).reshape(3, 3)
a5 = np.arange(9).reshape(3, 3)

print("\nAddition of Two 3 x 3 Arrays:")
print(a4 + a5)


# Same shape arrays.

a6 = np.arange(3).reshape(1, 3)
a7 = np.arange(3).reshape(1, 3)

print("\nBroadcasting Example 1:")
print(a6 + a7)


# One-element arrays.

a8 = np.arange(1).reshape(1, 1)
a9 = np.arange(1).reshape(1, 1)

print("\nBroadcasting Example 2:")
print(a8 + a9)


# 3 x 3 matrix and 1 x 3 vector.

aa = np.arange(9).reshape(3, 3)
aa2 = np.arange(3).reshape(1, 3)

print("\nBroadcasting Example 3:")
print(aa + aa2)


# 3D arrays.

aa = np.arange(9).reshape(1, 3, 3)
aa2 = np.arange(3).reshape(1, 1, 3)

print("\nBroadcasting Example 4:")
print(aa + aa2)


# 4 x 4 matrix and 1 x 4 vector.

aa = np.arange(16).reshape(4, 4)
aa2 = np.arange(4).reshape(1, 4)

print("\nBroadcasting Example 5:")
print(aa + aa2)


# 4 x 4 matrix and 4 x 1 column vector.

aa = np.arange(16).reshape(4, 4)
aa2 = np.arange(4).reshape(4, 1)

print("\nBroadcasting Example 6:")
print(aa + aa2)


# 3D broadcasting.

aa = np.arange(16).reshape(4, 4, 1)
aa2 = np.arange(4).reshape(1, 4)

print("\nBroadcasting Example 7:")
print(aa + aa2)


aa = np.arange(25).reshape(5, 5, 1)
aa2 = np.arange(5).reshape(1, 5)

print("\nBroadcasting Example 8:")
print(aa + aa2)


aa = np.arange(25).reshape(5, 5, 1)
aa2 = np.arange(5).reshape(5, 1)

print("\nBroadcasting Example 9:")
print(aa + aa2)


aa = np.arange(25).reshape(5, 5)
aa2 = np.arange(5).reshape(5)

print("\nBroadcasting Example 10:")
print(aa + aa2)


# Incompatible broadcasting example:
#
# a has shape (3, 3).
# a1 has shape (2, 2).
#
# These shapes are not compatible.
#
# Uncomment to see the error:
#
# a = np.arange(9).reshape(3, 3)
# a1 = np.arange(4).reshape(2, 2)
# print(a + a1)


# ============================================================
# SORTING
# ============================================================

# np.sort() returns a sorted copy of an array.
#
# np.argsort() returns the indices that would sort an array.
#
# array.sort() sorts the original array in place.

aa = np.array([34, -34, 56, 17, 11, 5, -100])

print("\nOriginal Array:")
print(aa)

print("\nSorted Array:")
print(np.sort(aa))

# Reverse order using slicing.

print("\nReverse Order:")
print(aa[::-1])

print("\nOriginal Array After np.sort():")
print(aa)

print("\nIndices That Would Sort the Array:")
print(np.argsort(aa))


# Sorting along axis 0.
# For a 1D array, axis=0 is the only axis.

print("\nSorting Along Axis 0:")
print(np.sort(aa, axis=0))


# In-place sorting.

aa.sort()

print("\nOriginal Array After In-place Sorting:")
print(aa)


# ============================================================
# BOOLEAN OPERATIONS
# ============================================================

# Comparison operators return Boolean arrays.
#
# Examples:
# >, <, >=, <=, ==, !=

a2 = np.array([1, 2, 3, 4, 5])
a1 = np.array([2, 3, 4, 5, 6])

print("\nFirst Array:")
print(a2)

print("\nSecond Array:")
print(a1)

print("\nElement-wise Greater Than:")
print(a1 > a2)

# Bitwise AND:
# & performs element-wise logical AND for Boolean arrays.
# For integer arrays, it performs bitwise AND.

print("\nBitwise AND:")
print(a1 & a2)

# Python's 'and' is not suitable for comparing
# complete NumPy arrays.
#
# Use np.logical_and() for element-wise logical AND.

print("\nLogical AND:")
print(np.logical_and(a1 > 2, a2 < 5))

