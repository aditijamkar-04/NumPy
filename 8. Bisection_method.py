
# ============================================================
# BISECTION METHOD
# ============================================================

import math
import numpy as np

# The Bisection Method is a numerical method used to find
# a root of a continuous function.
#
# It repeatedly divides an interval into two halves.
#
# Condition:
# If f(a) and f(b) have opposite signs, a root exists
# between a and b for a continuous function.
#
# This follows from the Intermediate Value Theorem.
#
# Example:
# f(x) = cos(x) - sin(x)
# Interval = [0, 1]
#
# f(0) = cos(0) - sin(0) = 1
# f(1) = cos(1) - sin(1) approximately -0.3012
#
# Since the signs are opposite, we can apply the
# Bisection Method.

def f(x):
    """Return the value of cos(x) - sin(x)."""
    return math.cos(x) - math.sin(x)


def bisection_method(low, high, tolerance=0.0000001,
                     max_iterations=100):
    """
    Find an approximate root using the Bisection Method.

    Parameters:
        low: Lower limit of the interval.
        high: Upper limit of the interval.
        tolerance: Acceptable error.
        max_iterations: Maximum number of iterations.
    """

    # Check whether the interval brackets a root.
    if f(low) * f(high) > 0:
        raise ValueError(
            "The function values must have opposite signs."
        )

    print("\nBisection Method")
    print("-" * 55)

    for iteration in range(1, max_iterations + 1):

        mid = (low + high) / 2

        print(
            f"Iteration {iteration}: "
            f"Low = {low:.8f}, "
            f"High = {high:.8f}, "
            f"Mid = {mid:.8f}, "
            f"f(Mid) = {f(mid):.8f}"
        )

        # Stop if the function value is sufficiently close to zero.
        if abs(f(mid)) <= tolerance:
            print("\nApproximate Root:", mid)
            return mid

        # Select the half interval containing the root.
        if f(low) * f(mid) < 0:
            high = mid
        else:
            low = mid

    print("\nMaximum iterations reached.")
    mid = (low + high) / 2
    print("Approximate Root:", mid)

    return mid


# Example 1: Find the root in the interval [0, 1].

print("\nExample 1: Bisection Method for [0, 1]")

low = 0
high = 1

root = bisection_method(low, high)


# Example 2:
# The interval [-10, 10] is not suitable for this function
# because f(-10) and f(10) do not have opposite signs.
#
# Uncomment the following lines to see the validation error:
#
# bisection_method(-10, 10)

