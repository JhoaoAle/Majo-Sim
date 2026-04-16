import numpy as np
from .fusion import SIGMA, VACUUM, FERMION
from .F_R_Matrixes import F, R


# R matrix in basis [VACUUM, FERMION]
def R_sigma_sigma_matrix():
    R_vac = R(SIGMA, SIGMA, VACUUM)[0, 0]
    R_ferm = R(SIGMA, SIGMA, FERMION)[0, 0]

    return np.diag([R_vac, R_ferm])


# Braid 1: exchange anyons (1,2)
#Acts directly on (SIGMA SIGMA) fusion channel. So it's just the R matrix.
def B1():
    return R_sigma_sigma_matrix()

# Braid 3: exchange anyons (3,4)
# Same as B1 due to symmetry of the fusion tree.
def B3():
    return R_sigma_sigma_matrix()

# Braid 2: exchange anyons (2,3)
#Non-trivial braid
def B2():
    F_mat = F(SIGMA, SIGMA, SIGMA, SIGMA)

    # Inverse F
    F_inv = F_mat.conj().T

    # Inverse F dot product R dot product F
    return F_inv @ R_sigma_sigma_matrix() @ F_mat


# Apply braid operator to AnyonState.
def apply_braid(state, braid_op):
    state.apply_operator(braid_op)