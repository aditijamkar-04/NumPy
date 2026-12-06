
# ============================================================
# STATISTICAL OPERATIONS ON NUMPY ARRAYS
# ============================================================

import math
import numpy as np

# Statistics:
# Statistics is the study of collecting, organizing,
# analyzing, interpreting, and presenting data.


# ------------------------------------------------------------
# TYPES OF DATA IN STATISTICS
# ------------------------------------------------------------

# 1. Numerical Data:
#    Data represented by numbers.
#
#    A. Discrete Data:
#       - Countable values.
#       - Usually whole numbers.
#       - Example: Number of laptops.
#
#    B. Continuous Data:
#       - Can take any value within a range.
#       - Example: Height, weight, temperature.
#
# 2. Categorical Data:
#    Data representing categories or groups.
#
#    A. Nominal Data:
#       - Categories without a natural order.
#       - Example: Gender, blood group.
#
#    B. Ordinal Data:
#       - Categories with a meaningful order.
#       - Example: Low, Medium, High.


# ------------------------------------------------------------
# FIRST MOMENT BUSINESS DECISIONS
# ------------------------------------------------------------

# Measures of central tendency:
# 1. Mean
# 2. Median
# 3. Mode


# A. MEAN
# Mean = Sum of all values / Number of values
#
# Example:
# Pizza prices = 100, 120, 90, 100, 120
#
# Mean = (100 + 120 + 90 + 100 + 120) / 5
#      = 106

pizza_prices = np.array([100, 120, 90, 100, 120])

mean_value = np.mean(pizza_prices)

print("\nPizza Prices:")
print(pizza_prices)

print("\nMean:")
print(mean_value)


# Outlier example:
# An outlier is an unusually high or low value
# compared with the other observations.

pizza_prices_with_outlier = np.array(
    [100, 120, 90, 100, 120, 560]
)

mean_with_outlier = np.mean(pizza_prices_with_outlier)

print("\nPizza Prices with Outlier:")
print(pizza_prices_with_outlier)

print("\nMean with Outlier:")
print(mean_with_outlier)

# Mean can be strongly influenced by extreme values.
# Therefore, the median may be more suitable when
# the dataset contains outliers.


# B. MEDIAN
# Median is the middle value after sorting the data.
#
# Odd number of elements:
# 90, 100, 100, 120, 120
# Median = 100
#
# Even number of elements:
# 90, 100, 100, 120, 120, 560
# Median = (100 + 120) / 2 = 110

median_odd = np.median(pizza_prices)
median_even = np.median(pizza_prices_with_outlier)

print("\nMedian of Original Prices:")
print(median_odd)

print("\nMedian with Outlier:")
print(median_even)

# Median is less affected by extreme values than the mean.


# C. MODE
# Mode is the most frequently occurring value.
#
# Mode can be used with numerical and categorical data.
#
# Example:
# Happy, Happy, Happy, Unhappy, Unhappy
# Mode = Happy
#
# If two values occur with the same highest frequency,
# the dataset may be bimodal.

# NumPy does not provide a direct np.mode() function.
# We can use np.unique() and frequency counting for
# a simple one-dimensional example.

sentiments = np.array(
    ["Happy", "Happy", "Happy", "Unhappy", "Unhappy"]
)

values, counts = np.unique(sentiments, return_counts=True)

mode_values = values[counts == counts.max()]

print("\nSentiment Data:")
print(sentiments)

print("\nMode:")
print(mode_values)


# ------------------------------------------------------------
# SECOND MOMENT BUSINESS DECISIONS
# ------------------------------------------------------------

# Measures of dispersion:
# 1. Range
# 2. Variance
# 3. Standard Deviation


# A. RANGE
# Range = Maximum Value - Minimum Value

data = np.array([10, 20, 30, 40, 50])

data_range = np.max(data) - np.min(data)

print("\nData:")
print(data)

print("\nRange:")
print(data_range)


# B. VARIANCE
# Variance measures how far the data values are spread
# around the mean.
#
# A larger variance indicates greater spread.
#
# np.var() calculates population variance by default.
# Use ddof=1 for sample variance.

variance_population = np.var(data)
variance_sample = np.var(data, ddof=1)

print("\nPopulation Variance:")
print(variance_population)

print("\nSample Variance:")
print(variance_sample)


# C. STANDARD DEVIATION
# Standard Deviation is the square root of variance.
#
# It expresses the spread in the same unit as the original data.
#
# np.std() calculates population standard deviation by default.
# Use ddof=1 for sample standard deviation.

standard_deviation_population = np.std(data)
standard_deviation_sample = np.std(data, ddof=1)

print("\nPopulation Standard Deviation:")
print(standard_deviation_population)

print("\nSample Standard Deviation:")
print(standard_deviation_sample)

