VACUUM = 0  
SIGMA = 1   # Ising anyon (non-Abelian)
FERMION = 2  # Majorana-like fermion

#List of allowed fusion outcomes for a × b.
def fuse(a, b):
    if a == VACUUM:
        return [b]
    if b == VACUUM:
        return [a]

    if a == SIGMA and b == SIGMA:
        return [VACUUM, FERMION]

    if (a == SIGMA and b == FERMION) or (a == FERMION and b == SIGMA):
        return [SIGMA]

    if a == FERMION and b == FERMION:
        return [VACUUM]

    return []

#Checks if c is a valid fustimesion outcome of a × b.
def is_valid_fusion(a, b, c):
    return c in fuse(a, b)