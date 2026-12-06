
"""
NUMPY 

Topics:
1. Random Number Generation
2. Statistical Functions
3. Central Limit Theorem (CLT)
4. Standardization
5. Newton-Raphson Method
6. Equally Spaced Values and Array Initialization
7. Transcendental Functions
8. Gaussian Probability Density Function
9. Bootstrapping
10. Reduction Functions
11. Cumulative Frequency and Probability
12. Permutation Testing
13. Trapezoidal Integration
14. Estimating Pi
15. Index Functions
16. Matrix Operations
"""

import numpy as np
import math


# ============================================================
# RANDOM NUMBER GENERATION
# ============================================================

# 1. np.random.rand()
# Generates random values between 0 (inclusive) and 1 (exclusive)
# using a uniform distribution.

random_values = np.random.rand(5)
print("\nRandom Values Using rand():")
print(random_values)


# 2. np.random.randn()
# Generates random values from the standard normal distribution.
# Mean = 0 and Standard Deviation = 1.

normal_values = np.random.randn(5)
print("\nRandom Values Using randn():")
print(normal_values)


# 3. np.random.randint(low, high, size)
# Generates random integers from low (inclusive)
# to high (exclusive).

random_integers = np.random.randint(1, 100, 5)
print("\nRandom Integers:")
print(random_integers)


# 4. np.random.choice(array, size)
# Randomly selects elements from an existing array.

data = np.arange(1, 11)

random_choices = np.random.choice(data, 5)

print("\nOriginal Data:")
print(data)

print("\nRandomly Selected Values:")
print(random_choices)
