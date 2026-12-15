import torch
import numpy as np

def make_tensor():
    """Return a 2x3 float32 tensor [[1, 2, 3], [4, 5, 6]]."""
    # TODO
    np_arr = np.array([[1,2,3],[4,5,6]], dtype=np.float32)
    return torch.from_numpy(np_arr)
