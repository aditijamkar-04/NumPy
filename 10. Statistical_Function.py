import numpy as np
import math

# ===========================================================
# STATISTICAL FUNCTIONS
# ============================================================

# 1. np.mean()  : Calculates the arithmetic mean.
# 2. np.median(): Calculates the median.
# 3. np.var()   : Calculates variance.
# 4. np.std()   : Calculates standard deviation.
# 5. np.max()   : Finds the maximum value.
# 6. np.min()   : Finds the minimum value.
# 7. Range     : Maximum value - Minimum value.

data = np.array([10, 20, 30, 40, 50])

print("\nStatistical Functions")

print("Mean:", np.mean(data))
print("Median:", np.median(data))
print("Variance:", np.var(data))
print("Standard Deviation:", np.std(data))
print("Maximum:", np.max(data))
print("Minimum:", np.min(data))
print("Range:", np.max(data) - np.min(data))


