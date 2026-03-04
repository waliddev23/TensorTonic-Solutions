import numpy as np

def tanh(x):
    """
    Implement Tanh activation function.
    """
    
    # Write code here
    return (np.exp(np.array(x)) - np.exp(-np.array(x)) ) /   (np.exp(np.array(x)) + np.exp(-np.array(x)) )