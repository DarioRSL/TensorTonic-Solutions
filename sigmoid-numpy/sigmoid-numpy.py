import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:
    """
    Returns the sigmoid value for a scalar or each element of a list.
    """
    x = np.asarray(x, dtype=float)
    result = np.exp(np.minimum(x, 0)) / (1 + np.exp(-np.abs(x)))
    return float(result) if x.ndim == 0 else result
    pass