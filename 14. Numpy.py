import numpy as np
import math



# ============================================================
# EQUALLY SPACED VALUES AND ARRAY INITIALIZATION
# ============================================================

# A. np.linspace(start, stop, num)
# Generates a specified number of equally spaced values
# between start and stop.
# Both endpoints are included by default.

a = np.linspace(0, 1)

print("\nnp.linspace(0, 1):")
print(a)

a = np.linspace(0, 1, 5)

print("\nnp.linspace(0, 1, 5):")
print(a)

a = np.linspace(0, 1, 10)

print("\nnp.linspace(0, 1, 10):")
print(a)


# B. np.zeros()
# Creates an array filled with zeros.
# Useful for initializing arrays, weights, and other values.

aa = np.zeros(3)

print("\nOne-Dimensional Zero Array:")
print(aa)

# astype() converts an array into another data type.

print("\nZero Array Converted to Integer:")
print(aa.astype("int"))

aa = np.zeros((3, 3))

print("\n3 x 3 Zero Matrix:")
print(aa)

aa = np.zeros((4, 6))

print("\n4 x 6 Zero Matrix:")
print(aa)


# C. np.ones()
# Creates an array filled with ones.

aa = np.ones((3, 3))

print("\n3 x 3 Ones Matrix:")
print(aa)

print("\n4 x 3 Ones Matrix:")
print(np.ones((4, 3)))


# D. np.eye()
# Creates an identity matrix.
# The main diagonal contains ones and other elements are zero.

print("\n3 x 3 Identity Matrix:")
print(np.eye(3, 3))

print("\n4 x 5 Identity Matrix:")
print(np.eye(4, 5))


# E. np.diag()
# Creates a diagonal matrix from the supplied values.

diagonal_matrix = np.diag([1, 2, 3, 4, 5])

print("\nDiagonal Matrix:")
print(diagonal_matrix)


# ============================================================
# TRANSCENDENTAL FUNCTIONS
# ============================================================

# Transcendental functions include logarithmic,
# exponential, and trigonometric functions.
#
# Logarithms:
# 1. Natural logarithm: Base e.
# 2. Base-10 logarithm: Base 10.
# 3. Base-2 logarithm: Base 2.
#
# np.sin() and np.cos() use angles in radians.

print("\nTranscendental Functions")

print("Natural Logarithm:", np.log(5))
print("Base-10 Logarithm:", np.log10(100))
print("Base-2 Logarithm:", np.log2(8))

print("Sine:", np.sin(10))
print("Cosine:", np.cos(30))

print("Exponential of 1:", np.exp(1))
print("Exponential of 2:", np.exp(2))

print("Tanh of 23:", np.tanh(23))
print("Tanh of -78:", np.tanh(-78))

