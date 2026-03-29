VACUUM = 0  
SIGMA = 1   #(Majorana)
FERMION = 2  #(Fermion)


def fuse(a, b):
    #List of allowed fusion outcomes for a × b.
    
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


def is_valid_fusion(a, b, c):
    """
    Checks if c is a valid fusion outcome of a × b.
    """
    return c in fuse(a, b)