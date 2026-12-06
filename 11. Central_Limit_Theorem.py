
import numpy as np
import math

# ============================================================
# CENTRAL LIMIT THEOREM (CLT)
# ============================================================

# Given:
# 1. Generate 100 random data points.
# 2. Select 1000 random samples from these data points.
# 3. Each sample contains 30 observations.
# 4. Calculate the mean of every sample.
# 5. Calculate the mean of all sample means.
#
# The Central Limit Theorem states that the sampling
# distribution of the sample mean approaches a normal
# distribution as the sample size becomes sufficiently large,
# under suitable conditions.
#
# The average of the sample means is approximately equal
# to the population mean.

def CLT(datapoints, sample_size=30, n_samples=1000):
    mean_list = []

    for i in range(n_samples):
        sample = np.random.choice(
            datapoints,
            sample_size,
            replace=True
        )

        mean_list.append(np.mean(sample))

    return np.mean(mean_list)


datapoints = np.random.randint(1, 500, 100)

clt_result = CLT(datapoints)

print("\nCentral Limit Theorem")
print("Original Data Mean:", np.mean(datapoints))
print("Mean of Sample Means:", clt_result)


