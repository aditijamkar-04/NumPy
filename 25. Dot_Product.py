
# ============================================================
# 4. DOT PRODUCT OF VECTORS
# ============================================================
import numpy as np
# Dot product:
#
# A = [1, 2, 3, 4, 5]
# B = [3, 4, 5, 6, 7]
#
# A . B = 1*3 + 2*4 + 3*5 + 4*6 + 5*7

a1 = np.array([1, 2, 3, 4, 5])
a2 = np.array([3, 4, 5, 6, 7])

dot_product = a1.dot(a2)

print("\nVector 1:")
print(a1)

print("\nVector 2:")
print(a2)

print("\nDot Product:")
print(dot_product)

# np.dot() can calculate dot products of vectors
# and matrix products for suitable 2D arrays.

