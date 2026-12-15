def f1_micro(y_true: list[int], y_pred: list[int]) -> float:
    
    """
    Returns the micro-averaged F1 score as a Python float. Rounding to four decimals is optional.
    """
    TP = 0
    for i in range(len(y_true)):
        if y_true[i] == y_pred[i]:
            TP += 1
    F1 = TP / len(y_true)
    return F1
            
    pass