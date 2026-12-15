def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    """
    Returns [precision, recall] as a list of two floats.
    """
    total = 0
    for i in range(k):
        if recommended[i] in relevant:
            total += 1
    Precision = total / k
    Recall = total / len(relevant)

    return [Precision, Recall]
        
    pass