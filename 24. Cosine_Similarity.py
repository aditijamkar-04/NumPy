
# ============================================================
# COSINE SIMILARITY
# ============================================================
import numpy as np

# Cosine Similarity measures the angle between two vectors.
#
# Formula:
#
# Cos(theta) = (A . B) / (|A| * |B|)
#
# A . B = Dot product of the vectors.
# |A|   = Magnitude of vector A.
# |B|   = Magnitude of vector B.
#
# Interpretation:
# 1. Value close to 1: Highly similar directions.
# 2. Value close to 0: Perpendicular vectors.
# 3. Value close to -1: Opposite directions.
#
# For binary document vectors, cosine similarity
# is commonly between 0 and 1.

def cosine_similarity(vector1, vector2):

    dot_product = np.dot(vector1, vector2)

    magnitude1 = np.linalg.norm(vector1)
    magnitude2 = np.linalg.norm(vector2)

    denominator = magnitude1 * magnitude2

    if denominator == 0:
        raise ValueError(
            "Cosine similarity is undefined for a zero vector."
        )

    return dot_product / denominator


similarity = cosine_similarity(vector1, vector2)

print("\nCosine Similarity:")
print(similarity)

# For identical non-zero vectors, cosine similarity = 1.

