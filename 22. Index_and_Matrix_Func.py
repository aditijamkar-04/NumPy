
# ============================================================
# INDEX FUNCTIONS
# ============================================================

import numpy as np
import math

# np.argmin() returns the index of the smallest value.
# np.argmax() returns the index of the largest value.

a = np.array([10, 5, 30, 2, 50])

print("\nIndex Functions")

print("Array:")
print(a)

print("Index of Minimum Value:")
print(np.argmin(a))

print("Index of Maximum Value:")
print(np.argmax(a))


# ============================================================
# MATRIX OPERATIONS
# ============================================================

# Matrix operations are widely used in:
# 1. Computer vision.
# 2. Machine learning.
# 3. Deep learning.
# 4. Scientific computing.
# 5. Image processing.
#
# Element-wise operations:
# + : Addition
# - : Subtraction
# * : Element-wise multiplication
#
# Matrix multiplication:
# @ : Matrix multiplication operator.

aa = np.array([
    [2, 3],
    [4, 5]
])

aa1 = np.array([
    [6, 7],
    [8, 9]
])

print("\nFirst Matrix:")
print(aa)

print("\nSecond Matrix:")
print(aa1)

print("\nMatrix Addition:")
print(aa + aa1)

print("\nMatrix Subtraction:")
print(aa - aa1)

print("\nElement-wise Multiplication:")
print(aa * aa1)

print("\nMatrix Multiplication:")
print(aa @ aa1)
