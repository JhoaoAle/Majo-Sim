import numpy as np
from anyon_model.hilbert_space import AnyonState
from anyon_model.braiding import B1,B2,B3

# Initial state |0⟩
state = AnyonState([1, 0])
print("Initial:", state)

# Save a copy
original_state = state.state.copy()

# Apply B2
B2_mat = B2()
state.apply_operator(B2_mat)
print("After B2:", state)

# Apply inverse of B2
B2_inv = np.linalg.inv(B2_mat)
state.apply_operator(B2_inv)
print("After B2 inverse:", state)

print("\nDifference from original:")
print(state.state - original_state)

# Check numerically
is_close = np.allclose(state.state, original_state)
print(is_close)

lhs = B1() @ B2() @ B1()
rhs = B2() @ B1() @ B2()

#Should be True
print(np.allclose(lhs, rhs))

#Should NOT conmute (Non abelian). Expect False
print(np.allclose(B1() @ B2(), B2() @ B1()))

#Phase shift (Pauli Z Gate)
U = B3() @ B3()
print(U)

H = B2() @ B1() @ B2()
print(H)



