import numpy as np
w = 0
b = 0.0
def _sigmoid(z: np.ndarray) -> np.ndarray:
    return np.where(z >= 0, 1/(1+np.exp(-z)), np.exp(z)/(1+np.exp(z)))   

def train_logistic_regression(X: np.ndarray, y: np.ndarray, lr: float = 0.1, steps: int = 1000) -> tuple[np.ndarray, float]:
    X = np.array(X, dtype = float)
    y = np.array(y, dtype = float)
    n, d = X.shape
    w = np.zeros(d)
    b = 0.0
    for _ in range(steps):
        p = _sigmoid(X @ w + b)
        error = p - y
        dw = X.T @ error / n
        db = np.mean(error)
        w -= lr * dw
        b -= lr * db
    return w, b
    

        
        
    
    
    
    pass