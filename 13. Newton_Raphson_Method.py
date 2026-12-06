import numpy as np
import math


# ============================================================
# NEWTON-RAPHSON METHOD
# ============================================================

# Newton-Raphson Method is a numerical method used
# to find the approximate root of an equation.
#
# Given:
# f(x) = x^3 - x - 2
#
# f'(x) = 3x^2 - 1
#
# Initial value:
# x = 2
#
# Formula:
# x_new = x - (f(x) / f'(x))
#
# Repeat the process until the difference between
# consecutive values becomes smaller than the tolerance.

def f(x):
    return x**3 - x - 2


def Df(x):
    return 3 * (x**2) - 1


def Newton_Raphson(x, tolerance=0.0000001,
                   max_iterations=100):

    for iteration in range(1, max_iterations + 1):

        derivative = Df(x)

        if abs(derivative) < 1e-12:
            raise ZeroDivisionError(
                "Derivative is too close to zero."
            )

        x_new = x - (f(x) / derivative)

        print(
            f"Iteration {iteration}: "
            f"x = {x_new:.10f}"
        )

        if abs(x_new - x) <= tolerance:
            return x_new

        x = x_new

    raise RuntimeError(
        "Newton-Raphson method did not converge."
    )


print("\nNewton-Raphson Method")

root = Newton_Raphson(2)

print("Approximate Root:", root)
print("Function Value at Root:", f(root))


