
# ============================================================
# TRAPEZOIDAL INTEGRATION
# ============================================================

import numpy as np
import math

# Numerical integration estimates the area under a curve.
#
# Given:
# f(x) = sin(x) / x
# Interval = [-10, 10]
#
# At x = 0, the function has a removable discontinuity.
# Its limiting value is 1.
#
# Trapezoidal Rule:
#
# Area = (h / 2) * [
#       y0 + 2(y1 + y2 + ... + y(n-1)) + yn
# ]
#
# h = (b - a) / n

def f(x):

    if x == 0:
        return 1.0

    return np.sin(x) / x


def trapezoidal(a=-10, b=10, n=1000):

    if n <= 0:
        raise ValueError("n must be greater than zero.")

    x = np.linspace(a, b, n + 1)

    y = np.array([f(value) for value in x])

    h = (b - a) / n

    area = (h / 2) * (
        y[0]
        + 2 * np.sum(y[1:-1])
        + y[-1]
    )

    return area


area = trapezoidal(-10, 10, 1000)

print("\nTrapezoidal Integration")
print("Approximate Area:", area)

