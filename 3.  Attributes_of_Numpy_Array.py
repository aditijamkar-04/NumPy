
# ============================================================
#  ATTRIBUTES OF NUMPY ARRAYS
# ============================================================

import numpy as np
# Creating a 2D array for attribute demonstrations.

l1 = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

a1 = np.array(l1)

# ndim: Number of dimensions

print("\nNumber of Dimensions:")
print(a1.ndim)

# shape: Number of rows and columns

print("\nShape:")
print(a1.shape)

# size: Total number of elements

print("\nTotal Number of Elements:")
print(a1.size)

# dtype: Data type of elements

print("\nData Type:")
print(a1.dtype)

# itemsize: Memory used by one element

print("\nElement Size:")
print(a1.itemsize, "bytes")

# nbytes: Total memory used by array elements

print("\nTotal Array Memory:")
print(a1.nbytes, "bytes")
