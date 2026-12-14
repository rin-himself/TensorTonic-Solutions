import numpy as np

def apply_homogeneous_transform(T: list, points: list) -> np.ndarray:
    """
    Returns transformed points with shape (3,) or (N, 3).
    """
    def transform(points):
        homogeneous = [points[0],points[1], points[2], 1]
        result = []
        for row in range(3):
            total = 0
            for column in range(4):
                total += T[row][column]*homogeneous[column]
            result.append(total)
        return result
    if isinstance(points[0], list):
        return np.array([transform(point) for point in points])
    return np.array(transform(points))
    