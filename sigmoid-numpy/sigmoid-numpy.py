import numpy as np

# need a way to compute exponential function ?  
def sigmoid(x):
    """
    Vectorized sigmoid function.
    """
    x = np.array(x)
    sig = 1 / ( 1 + np.exp(-x))
    # Write code here
    return sig 