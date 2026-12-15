import torch
import numpy as np
def grad_wss(w_list, x_list):
    """Build w (requires_grad) and x from lists, compute
    loss = 0.5 * sum((w * x)**2), backward, return w.grad
    as a list of floats rounded to 4 decimals.
    """
    # TODO
    w = torch.from_numpy(np.array(w_list))
    w.requires_grad_(True)
    x = torch.from_numpy(np.array(x_list))
    x.requires_grad=False

    L = 0.5 * torch.sum((w * x)**2)
    

    L.backward()
    return [round(x, 4) for x in w.grad.tolist()]