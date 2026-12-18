import numpy as np
def sobel_edges(image: list) -> list:
    """
    Returns the zero-padded Sobel gradient magnitude at every pixel.
    """
    import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

def sobel_edges(image):
    image = np.asarray(image, dtype=float)
    padded = np.pad(image, 1, mode="constant")

    Kx = np.array([[-1, 0, 1],
                   [-2, 0, 2],
                   [-1, 0, 1]])

    Ky = np.array([[-1, -2, -1],
                   [ 0,  0,  0],
                   [ 1,  2,  1]])

    windows = sliding_window_view(padded, (3, 3))

    gx = np.sum(windows * Kx, axis=(-2, -1))
    gy = np.sum(windows * Ky, axis=(-2, -1))

    return np.sqrt(gx**2 + gy**2).tolist()
    pass