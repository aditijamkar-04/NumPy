
# ============================================================
# REDUCTION FUNCTIONS IN NUMPY
# ============================================================

import numpy as np
import math

# Reduction functions summarize multiple array elements
# into one or more values.
#
# np.sum()  : Calculates sum.
# np.prod() : Calculates product.
# np.mean() : Calculates mean.
# np.max()  : Finds maximum.
# np.min()  : Finds minimum.
# np.cumsum(): Calculates cumulative sum.
#
# For a 2D array:
# axis=0 means column-wise operation.
# axis=1 means row-wise operation.

aa1 = np.array([10, 20, 30, 45, 67, 89, 90])

print("\nOne-Dimensional Reduction Functions")

print("Array:", aa1)
print("Sum:", np.sum(aa1))
print("Product:", np.prod(aa1))
print("Mean:", np.mean(aa1))
print("Maximum:", np.max(aa1))
print("Minimum:", np.min(aa1))
print("Cumulative Sum:", np.cumsum(aa1))


# Two-dimensional reduction examples.

aa2 = np.array([
    [3, 4],
    [5, 6]
])

print("\nTwo-Dimensional Array:")
print(aa2)

print("Mean Column-wise:", np.mean(aa2, axis=0))
print("Mean Row-wise:", np.mean(aa2, axis=1))

print("Sum Column-wise:", np.sum(aa2, axis=0))
print("Sum Row-wise:", np.sum(aa2, axis=1))

print("Product Column-wise:", np.prod(aa2, axis=0))
print("Product Row-wise:", np.prod(aa2, axis=1))

print("Maximum:", np.max(aa2))
print("Minimum:", np.min(aa2))

print("Minimum Column-wise:", np.min(aa2, axis=0))
print("Minimum Row-wise:", np.min(aa2, axis=1))

