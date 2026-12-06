
# ============================================================
# NUMPY - NUMERICAL PYTHON
# ============================================================

# NumPy stands for Numerical Python.
# It is a fundamental Python library for numerical computing.
#
# NumPy provides multidimensional arrays.
# NumPy arrays are generally homogeneous, meaning their
# elements have the same data type.
#
# NumPy arrays have a fixed size after creation.
# NumPy operations are generally more efficient than
# equivalent operations using ordinary Python lists.


# ============================================================
# INTRODUCTION TO NUMPY ARRAYS
# ============================================================

# Examples of array dimensions:
#
# 1D array: [1, 2, 3, 4, 5, 6]  -> Vector
# 2D array: [[1, 2], [3, 4]]    -> Matrix
# 3D array: Multiple 2D arrays  -> 3D array
# Above 3D: Multidimensional arrays / tensors
#
# In mathematics and physics, a vector can represent
# magnitude and direction.
#
# NumPy terminology:
# 1D -> One-dimensional array
# 2D -> Two-dimensional array
# 3D -> Three-dimensional array
#
# Syntax:
# import numpy as np
#
# array_name = np.array([item1, item2, ..., item_n])
#
# np.array() accepts array-like data, including lists.


# ============================================================
# IMPORT NUMPY
# ============================================================

import numpy as np
import sys

print("NumPy Version:", np.__version__)


# ============================================================
# PYTHON LISTS VS NUMPY ARRAYS
# ============================================================

# Example 1: Python list

lst = [2, 3, 4, 5, 6]

# Adding an integer directly to a list is not supported.
# lst + 1  # TypeError

# Example 2: NumPy array

a = np.array([2, 3, 4, 5, 6])

print("\nOriginal Array:")
print(a)

print("\nAdding 1 to Every Element:")
print(a + 1)


# ============================================================
# ADDITION OF TWO LISTS AND NUMPY ARRAYS
# ============================================================

a1 = [2, 3, 4, 5, 6]
a2 = [7, 8, 9, 10, 11]

# Python list addition joins the two lists.

print("\nPython List Addition:")
print(a1 + a2)

# NumPy array addition performs element-wise addition.

b1 = np.array(a1)
b2 = np.array(a2)

print("\nNumPy Array Addition:")
print(b1 + b2)

# Same operation using a loop.

result = []

for i in range(len(a1)):
    result.append(a1[i] + a2[i])

print("\nAddition Using a Loop:")
print(result)


# ============================================================
# CREATING ARRAYS WITH DIFFERENT DATA TYPES
# ============================================================

# Integer array

a1 = np.array([3, 4, 5, 6, 7, 8])

print("\nInteger Array:")
print(a1)

# Float array

a2 = np.array([2.3, 45, 8.9, 10])

print("\nFloat Array:")
print(a2)

# Mixed string and numeric values.
# NumPy converts the values into a common compatible data type.

a3 = np.array(["mayur", 45.3, 23])

print("\nMixed Data Array:")
print(a3)


# ============================================================
#  ARRAY TYPE, DIMENSIONS AND DATA TYPE
# ============================================================

aa = np.array([56, 78, 90, 100, 543])

print("\nArray:")
print(aa)

# type() tells us the Python object type.

print("\nPython Object Type:")
print(type(aa))

# ndim tells us the number of dimensions.

print("\nNumber of Dimensions:")
print(aa.ndim)

# dtype tells us the data type of array elements.

print("\nArray Data Type:")
print(aa.dtype)

# itemsize tells us the size of one element in bytes.

print("\nSize of One Element:")
print(aa.itemsize, "bytes")

# nbytes tells us the total memory used by array elements.

print("\nTotal Array Element Memory:")
print(aa.nbytes, "bytes")

# sys.getsizeof() includes the Python object overhead too.

print("\nTotal Python Object Size:")
print(sys.getsizeof(aa), "bytes")


# ============================================================
# TWO-DIMENSIONAL ARRAY
# ============================================================

aa2 = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("\nTwo-Dimensional Array:")
print(aa2)

print("\nNumber of Dimensions:")
print(aa2.ndim)

print("\nArray Shape:")
print(aa2.shape)

# Accessing the element at row index 1 and column index 1.
# Python indexing starts from 0.

print("\nElement at Index [1, 1]:")
print(aa2[1, 1])


# ============================================================
# THREE-DIMENSIONAL ARRAY
# ============================================================

aa3 = np.array([
    [
        [0, 1],
        [1, 2]
    ],
    [
        [4, 5],
        [6, 7]
    ]
])

print("\nThree-Dimensional Array:")
print(aa3)

print("\nNumber of Dimensions:")
print(aa3.ndim)

print("\nArray Shape:")
print(aa3.shape)

print("\nArray Data Type:")
print(aa3.dtype)

print("\nArray Memory:")
print(aa3.nbytes, "bytes")


# ============================================================
# IDENTITY MATRIX
# ============================================================

# np.eye() creates an identity matrix.

identity_matrix = np.eye(3)

print("\nIdentity Matrix:")
print(identity_matrix)
