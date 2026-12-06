import numpy as np
import math


# ============================================================
# STANDARDIZATION
# ============================================================

# Standardization converts data into Z-scores.
#
# Formula:
# Z = (X - Mean) / Standard Deviation
#
# Each data point:
# 1. Subtract the mean.
# 2. Divide the result by the standard deviation.
#
# After standardization:
# Mean is approximately 0.
# Standard deviation is approximately 1.

data = np.random.randint(1, 500, 100)

mean_value = np.mean(data)
standard_deviation = np.std(data)

if standard_deviation == 0:
    raise ValueError("Standard deviation cannot be zero.")

standardization = (data - mean_value) / standard_deviation

print("\nStandardization")
print("Original Data:")
print(data)

print("Mean Before Standardization:", mean_value)
print("Standard Deviation Before Standardization:",
      standard_deviation)

print("Standardized Data:")
print(standardization)

print("Mean After Standardization:",
      np.mean(standardization))

print("Standard Deviation After Standardization:",
      np.std(standardization))


