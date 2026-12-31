import numpy as np

def initialize_mcts_edges(policy_logits: np.ndarray, legal_mask: np.ndarray) -> dict:
    """
    Returns: N as an int64 array; W, Q, and P as float64 arrays in a dictionary.
    """
    logits = np.asarray(policy_logits, dtype=np.float64)
    legal = np.asarray(legal_mask, dtype=bool)
    count = logits.size

    largest = -np.inf
    for action in range(count):
        if legal[action] and logits[action] > largest:
            largest = logits[action]

    priors = np.zeros(count, dtype=np.float64)
    total = np.float64(0.0)
    for action in range(count):
        if legal[action]:
            priors[action] = np.exp(logits[action] - largest)
            total += priors[action]

    for action in range(count):
        priors[action] /= total

    return {
        "N": np.zeros(count, dtype=np.int64),
        "W": np.zeros(count, dtype=np.float64),
        "Q": np.zeros(count, dtype=np.float64),
        "P": priors,
    }

    
    pass
