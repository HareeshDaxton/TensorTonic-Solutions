import numpy as np
from collections import Counter

def mean_median_mode(x):
    """
    Compute mean, median, and mode.
    """
    # Write code here
    x = np.array(x)
    mean = np.mean(x)
    median = np.median(x)

    feq = Counter(x)
    feq_max = max(feq.values())
    mode = min(k for k, v in feq.items() if v == feq_max)

    return float(mean), float(median), float(mode)
