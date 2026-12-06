
#!/usr/bin/env python
# coding: utf-8

"""
NUMPY - 1
Topics:
1. Introduction to NumPy
2. Vectorization and SIMD
3. Applications of NumPy
4. Numerical Methods
5. Bisection Method
6. Creating NumPy Arrays
7. Random Number Generation
8. Statistical Operations
"""

import math
import numpy as np


# ============================================================
# INTRODUCTION TO NUMPY
# ============================================================

# NumPy stands for Numerical Python.
# It is a Python library used for numerical and scientific computing.
#
# Important features:
# 1. NumPy supports multidimensional arrays.
# 2. NumPy arrays generally store homogeneous data.
# 3. NumPy arrays have a fixed size after creation.
# 4. NumPy arrays store elements in a contiguous memory block
#    in the common default layout.
# 5. NumPy operations are generally faster than equivalent
#    Python loops for large numerical datasets.
# 6. NumPy supports vectorization.

# Memory concept:
# A Python list stores references to Python objects.
# A NumPy array stores its elements in a typed data buffer.
# Therefore, NumPy can use memory more efficiently for
# homogeneous numerical data.


# ============================================================
#  VECTORIZATION AND SIMD
# ============================================================

# Vectorization means applying an operation to an entire
# array instead of explicitly writing a Python loop.

# Example without NumPy vectorization:

l1 = [1, 2, 3, 4]
l2 = [1, 2, 3, 4]

# Python list addition joins the two lists.
list_addition = l1 + l2

# Element-wise addition using a loop.
loop_addition = []

for i in range(len(l1)):
    loop_addition.append(l1[i] + l2[i])

print("\nList Concatenation:")
print(list_addition)

print("\nElement-wise Addition Using a Loop:")
print(loop_addition)


# Example using NumPy vectorization:

vector1 = np.array([1, 2, 3, 4])
vector2 = np.array([1, 2, 3, 4])

vector_addition = vector1 + vector2

print("\nNumPy Vectorized Addition:")
print(vector_addition)

# SIMD:
# SIMD stands for Single Instruction, Multiple Data.
# It allows a processor to perform the same operation
# on multiple data elements in parallel.
#
# SISD: Single Instruction, Single Data.
# SIMD: Single Instruction, Multiple Data.
#
# Modern processors may support SIMD instruction sets
# such as SSE and AVX.
#
# NumPy can use optimized low-level libraries and processor
# instructions for certain operations. However, not every
# NumPy operation automatically uses SIMD.
