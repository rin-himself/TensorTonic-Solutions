import numpy as np

def manhattan_distance(x: list, y: list) -> float:
    """
    Returns the Manhattan distance as a Python float.
    """
    d = 0
    for i in range(len(x)):
        d += np.abs(x[i] - y[i])
    return d    
        
    pass