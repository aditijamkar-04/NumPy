import numpy as np
import math


# ============================================================
# BOOTSTRAPPING
# ============================================================

# Bootstrapping is a resampling technique used
# to estimate the uncertainty of a statistic.
#
# Procedure:
# 1. Start with an original dataset.
# 2. Randomly select samples with replacement.
# 3. Calculate the median of each sample.
# 4. Repeat the procedure many times.
# 5. Sort the calculated medians.
# 6. Find the 2.5th and 97.5th percentiles.
#
# These percentiles form an approximate 95% bootstrap
# confidence interval for the median.

def bootstrapping(data, n_samples=1000, sample_size=30):

    median_list = []

    for i in range(n_samples):

        sample = np.random.choice(
            data,
            sample_size,
            replace=True
        )

        median_list.append(np.median(sample))

    lower_limit = np.percentile(median_list, 2.5)
    upper_limit = np.percentile(median_list, 97.5)

    return lower_limit, upper_limit


data = np.random.randn(100)

lower, upper = bootstrapping(data)

print("\nBootstrapping")
print("Original Data Median:", np.median(data))
print("Lower 95% Confidence Limit:", lower)
print("Upper 95% Confidence Limit:", upper)

