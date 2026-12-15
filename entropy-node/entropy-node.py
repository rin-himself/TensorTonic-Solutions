import numpy as np

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    y = np.asarray(y)
    _, counts = np.unique(y, return_counts = True)
    p = counts / y.shape[0]
    H = p * np.log2(p)
    return -H.sum()
    
    pass