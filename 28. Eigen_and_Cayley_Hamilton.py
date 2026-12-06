
# ============================================================
# EIGENVALUES AND EIGENVECTORS
# ============================================================
import numpy as np
"""
Eigenvalues and eigenvectors are important in:
1. Machine Learning.
2. Principal Component Analysis (PCA).
3. Dimensionality Reduction.
4. Image Processing.

Formula:

A v = lambda v

A = Square matrix.
v = Eigenvector.
lambda = Eigenvalue.

An eigenvector is a non-zero vector whose direction
does not change when multiplied by the matrix.
Its magnitude may change.
"""
eigen_matrix = np.array([
    [4, 2],
    [1, 3]
])

eigenvalues, eigenvectors = np.linalg.eig(eigen_matrix)

print("\nEigenvalues:")
print(eigenvalues)

print("\nEigenvectors:")
print(eigenvectors)


# ============================================================
#  CAYLEY-HAMILTON THEOREM
# ============================================================

# Cayley-Hamilton Theorem:
# Every square matrix satisfies its own characteristic equation.
#
# A square matrix has the same number of rows and columns.
#
# Characteristic equation:
#
# det(A - lambda * I) = 0
#
# I = Identity matrix.
# lambda = Eigenvalue.
#
# Note:
# The characteristic polynomial is obtained by expanding
# the determinant equation.
# Substituting the matrix A into its own characteristic
# polynomial gives the zero matrix.
