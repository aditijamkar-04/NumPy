
# ============================================================
# GAUSSIAN PROBABILITY DENSITY FUNCTION
# ============================================================

import numpy as np
import math

# Gaussian PDF represents the probability density
# of a value under a normal distribution.
#
# Formula:
#
# PDF(x) = 1 / sqrt(2 * pi * variance)
#          * exp(-((x - mean)^2) / (2 * variance))
#
# Note:
# PDF gives probability density, not the probability
# of one exact continuous value.

def Gaussian_PDF(data):

    mean_value = np.mean(data)
    variance = np.var(data)

    if variance == 0:
        raise ValueError(
            "Variance must be greater than zero."
        )

    exponent = -((data - mean_value) ** 2) / (2 * variance)

    coefficient = 1 / np.sqrt(2 * np.pi * variance)

    answer = coefficient * np.exp(exponent)

    return answer


data = np.random.randn(50)

pdf_values = Gaussian_PDF(data)

print("\nGaussian Probability Density Function")
print("Original Data:")
print(data)

print("Gaussian PDF Values:")
print(pdf_values)

