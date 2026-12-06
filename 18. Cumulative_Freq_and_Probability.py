
# ============================================================
# CUMULATIVE FREQUENCY AND PROBABILITY
# ============================================================

import numpy as np
import math

# Given:
# Data = [1, 2, 3, 4, 5, 6, 7]
#
# Cumulative frequency:
# 1, 2, 3, 4, 5, 6, 7
#
# Cumulative probability:
# Cumulative frequency / Total observations
#
# This example assumes every value occurs once.

datapoints = np.array([1, 2, 3, 4, 5, 6, 7])

unique_values, frequencies = np.unique(
    datapoints,
    return_counts=True
)

cumulative_frequency = np.cumsum(frequencies)

cumulative_probability = (
    cumulative_frequency / len(datapoints)
)

print("\nCumulative Frequency and Probability")

print("Values:")
print(unique_values)

print("Frequencies:")
print(frequencies)

print("Cumulative Frequency:")
print(cumulative_frequency)

print("Cumulative Probability:")
print(cumulative_probability)

