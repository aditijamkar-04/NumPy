

# ============================================================
# PERMUTATION TESTING
# ============================================================

import numpy as np
import math

# Hypothesis testing helps us examine whether an observed
# difference between groups could reasonably occur by chance.
#
# Permutation testing:
# 1. Generate two samples.
# 2. Calculate their original difference in means.
# 3. Combine both samples.
# 4. Shuffle the combined data.
# 5. Divide it into two groups of the original sizes.
# 6. Calculate the difference in means.
# 7. Repeat many times.
# 8. Compare the shuffled differences with the original
#    observed difference.
#
# This example uses a two-sided permutation test.

def permutation_test(
    n_permutations=1000,
    sample_size=50
):

    # Generate two random samples.
    s1 = np.random.randint(0, 100, sample_size)
    s2 = np.random.randint(0, 100, sample_size)

    # Calculate the original difference in means.
    mean1 = np.mean(s1)
    mean2 = np.mean(s2)

    original_difference = mean1 - mean2

    # Combine both samples.
    combined = np.concatenate([s1, s2])

    differences = []

    for i in range(n_permutations):

        # Create a shuffled copy for each permutation.
        shuffled = np.random.permutation(combined)

        new_s1 = shuffled[:sample_size]
        new_s2 = shuffled[sample_size:]

        new_difference = (
            np.mean(new_s1) - np.mean(new_s2)
        )

        differences.append(new_difference)

    differences = np.array(differences)

    # Two-sided p-value with a small-sample correction.
    p_value = (
        1 + np.sum(
            np.abs(differences) >= abs(original_difference)
        )
    ) / (n_permutations + 1)

    return original_difference, differences, p_value


observed_difference, differences, p_value = permutation_test(
    n_permutations=1000,
    sample_size=50
)

print("\nPermutation Test")

print("Observed Difference in Means:")
print(observed_difference)

print("Number of Permutation Differences:")
print(len(differences))

print("First 10 Permutation Differences:")
print(differences[:10])

print("Permutation Test P-value:")
print(p_value)

