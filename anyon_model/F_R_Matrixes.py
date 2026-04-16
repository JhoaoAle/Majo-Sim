import numpy as np
from .fusion import SIGMA, VACUUM, FERMION

"""
Both matrixes have only one non trivial case on which the result is a scalar matrix. 

Otherwise the result is one scalar.
"""

# Returns F-matrix for Ising anyons. Indices correspond to intermediate fusion channels.
def F(a, b, c, outcome):
    # Only nontrivial sector: SIGMA*SIGMA*SIGMA to SIGMA
    if a == SIGMA and b == SIGMA and c == SIGMA and outcome == SIGMA:
        return np.array([
            [1/np.sqrt(2),  1/np.sqrt(2)],
            [1/np.sqrt(2), -1/np.sqrt(2)]
        ])

    # All other cases are 1D 
    return np.array([[1.0]])

# Returns R-matrix
def R(a, b, outcome):
    if a == SIGMA and b == SIGMA:
        if outcome == VACUUM: return np.array([[np.exp(-1j * np.pi / 8)]])
        elif outcome == FERMION: return np.array([[np.exp(3j * np.pi / 8)]])
    # All other cases are 1D 
    return np.array([[1.0]])