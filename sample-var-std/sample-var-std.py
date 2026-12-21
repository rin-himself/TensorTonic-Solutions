import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    x = np.array(x, dtype = float)
    m = np.mean(x)
    n = len(x)
    s = np.sum((x - m)**2) / (n-1)
    std = np.sqrt(s)
    return {"variance": s, "standard_deviation": std}
    pass