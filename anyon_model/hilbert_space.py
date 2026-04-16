import numpy as np
from .fusion import SIGMA, VACUUM, FERMION, fuse

"""
This class represents the fusion basis for 4 SIGMA anyons with total charge = VACUUM (1, the trivial state).

Basis states correspond to intermediate fusion channel:
    (SIGMA SIGMA) → x, where x is either 1 or PSI (FERMION) 

So the Hilbert space is 2D.
"""
class FusionBasis:
    def __init__(self):
        # Allowed intermediate fusion outcomes for SIGMA × SIGMA
        self.basis_labels = [VACUUM, FERMION]  # [1, PSI]
        self.dim = len(self.basis_labels)

    def __repr__(self):
        labels = ["1" if x == VACUUM else "PSI" for x in self.basis_labels]
        return f"FusionBasis({labels})"

"""
Quantum state in the fusion basis of 4 SIGMA anyons.

State vector corresponds to amplitudes over:
    |1⟩ and |PSI⟩ fusion channels.
"""
class AnyonState:
    def __init__(self, amplitudes, basis=None):
        self.basis = basis if basis is not None else FusionBasis()
        self.state = np.array(amplitudes, dtype=complex)

        if len(self.state) != self.basis.dim:
            raise ValueError("State dimension does not match basis.")

        self.normalize()

    def normalize(self):
        norm = np.linalg.norm(self.state)
        if norm == 0:
            raise ValueError("Zero vector cannot be normalized.")
        self.state /= norm

    def apply_operator(self, operator):
        # Apply a unitary operator to the state.
        if operator.shape != (self.basis.dim, self.basis.dim):
            raise ValueError("Operator has wrong dimension.")
        self.state = operator @ self.state


    def probabilities(self):
        # Return measurement probabilities in current basis.
        probs = np.abs(self.state) ** 2
        return probs / probs.sum()

    # Simulate measurement in fusion basis. Collapses state to ket 1 or ket PSI.

    def measure(self):
        probs = self.probabilities()
        outcome_index = np.random.choice(len(probs), p=probs)

        collapsed = np.zeros_like(self.state)
        collapsed[outcome_index] = 1.0

        self.state = collapsed

        label = self.basis.basis_labels[outcome_index]
        label_str = "1" if label == VACUUM else "PSI"

        return label, label_str

    def __repr__(self):
        return f"AnyonState({self.state})"