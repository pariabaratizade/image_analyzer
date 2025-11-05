import numpy as np

def compute_statistics(image):
    mean_val = np.mean(image)
    var_val = np.var(image)
    min_val = np.min(image)
    max_val = np.max(image)
    return mean_val, var_val, min_val, max_val
