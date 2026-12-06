
# ============================================================
#  ESTIMATING PI USING MONTE CARLO METHOD
# ============================================================

import numpy as np
import math

# The Monte Carlo Method uses random sampling
# to estimate mathematical quantities.
#
# Consider a square with side length 1.
# A quarter circle of radius 1 is inside the square.
#
# Area of square = 1
# Area of quarter circle = pi / 4
#
# Therefore:
#
# pi approximately equals:
# 4 * (Number of points inside circle / Total points)

def estimate_pi(n_points=100000):

    x = np.random.rand(n_points)
    y = np.random.rand(n_points)

    inside_circle = (x**2 + y**2) <= 1

    pi_estimate = (
        4 * np.sum(inside_circle) / n_points
    )

    return pi_estimate


print("\nMonte Carlo Estimation of Pi")
print("Estimated Pi:", estimate_pi())

