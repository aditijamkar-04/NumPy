"""
NUMPY - 3

Topics:
1. Document Distance
2. Vocabulary and One-Hot Encoding
3. Cosine Similarity
4. Vector and Matrix Operations
5. Broadcasting
6. Determinant, Inverse and Matrix Rank
7. Eigenvalues and Eigenvectors
8. Cayley-Hamilton Theorem
9. Reshaping and Flattening
10. Broadcasting Examples
11. Sorting and Searching
12. Boolean Operations
"""

import numpy as np


# ============================================================
# DOCUMENT DISTANCE
# ============================================================

# Document Distance is used to measure how similar
# or different two documents are.
#
# Example:
#
# D1 = "I Love Programming"
# D2 = "I Love Programming"
#
# These two documents contain exactly the same words.
#
# To compare documents mathematically, we first convert
# the documents into numerical vectors.


# ============================================================
# VOCABULARY AND ONE-HOT ENCODING
# ============================================================

# Vocabulary:
# Vocabulary contains all unique words present in the documents.
#
# D1 = "I Love Programming"
# D2 = "I Love Programming"
#
# Vocabulary = ["I", "Love", "Programming"]
#
# One-hot encoding:
# Each unique word is represented by a vector.
# The position corresponding to the word is 1.
# All other positions are 0.
#
# I           = [1, 0, 0]
# Love        = [0, 1, 0]
# Programming = [0, 0, 1]
#
# Document vector using binary presence:
# D1 = [1, 1, 1]
# D2 = [1, 1, 1]
#
# Note:
# The document vectors above represent word presence,
# not individual one-hot word vectors.

documents = [
    "I Love Programming",
    "I Love Programming"
]

# Convert documents into lowercase words.
tokenized_documents = [
    document.lower().split()
    for document in documents
]

# Create a sorted vocabulary of unique words.
vocabulary = sorted(
    set(
        word
        for document in tokenized_documents
        for word in document
    )
)

print("\nDocument Distance")
print("Vocabulary:")
print(vocabulary)


# Create binary document vectors.
def create_document_vector(document, vocabulary):

    words = document.lower().split()

    vector = [
        1 if word in words else 0
        for word in vocabulary
    ]

    return np.array(vector)


v1 = create_document_vector(documents[0], vocabulary)
v2 = create_document_vector(documents[1], vocabulary)

print("\nDocument 1 Vector:")
print(v1)

print("\nDocument 2 Vector:")
print(v2)

