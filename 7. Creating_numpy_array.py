
# ============================================================
# CREATING NUMPY ARRAYS MANUALLY
# ============================================================

import math
import numpy as np

# Syntax:
# array_name = np.array([item1, item2, ..., itemN])

a1 = np.array([3, 4, 5, 6, 7])
a2 = np.array([6, 7, 8, 9, 10])

print("\nArray 1:")
print(a1)

print("\nArray 2:")
print(a2)

print("\nAddition of Two NumPy Arrays:")
print(a1 + a2)


# ============================================================
# CREATING NUMPY ARRAYS USING FUNCTIONS
# ============================================================

# A. np.arange(start, stop, step)
# Creates an array containing evenly spaced values.
# The stop value is excluded.

aa4 = np.arange(10)
print("\nnp.arange(10):")
print(aa4)

aa5 = np.arange(0, 3, 1)
print("\nnp.arange(0, 3, 1):")
print(aa5)


# B. np.random.rand()
# Generates random values from a uniform distribution
# between 0 (inclusive) and 1 (exclusive).

r1 = np.random.rand(5)
print("\nRandom Values Using rand():")
print(r1)


# C. np.random.randn()
# Generates random values from the standard normal distribution.
# Mean = 0 and Standard Deviation = 1.

r2 = np.random.randn(5)
print("\nRandom Values Using randn():")
print(r2)

r3 = np.random.randn(3, 3)
print("\n3 x 3 Random Array Using randn():")
print(r3)


# D. np.random.rand(rows, columns)
# Generates a multidimensional random array.

r4 = np.random.rand(3, 3)
print("\n3 x 3 Random Array Using rand():")
print(r4)


# E. np.random.randint(low, high, size)
# Generates random integers from low (inclusive)
# to high (exclusive).

r5 = np.random.randint(0, 5)
print("\nRandom Integer:")
print(r5)

random_matrix = np.random.randint(0, 5, (3, 3))
print("\nRandom 3 x 3 Integer Array:")
print(random_matrix)


# F. np.random.choice(array, size)
# Selects random elements from the given array.

arr = np.arange(10)

random_choices = np.random.choice(arr, 5)

print("\nOriginal Array:")
print(arr)

print("\nRandom Choices:")
print(random_choices)

