"""two helpers of toe_pass13157_small.py, without its command line"""
import numpy as np
import toe_pass13155_whole as W


class Put:
    """newborn at a chosen place, no noise"""

    def __init__(s, c):
        s.c = c

    def dirichlet(s, a):
        return s.c

    def normal(s, size):
        return np.zeros(size)


def top(f):
    """pitch of the fastest wave of the list, number of waves with wrong stiffness"""
    E, l, M, w, bad = W.spectrum(np.array(f.Y), np.array(sorted(f.T)))
    return (float(w[-1]) if len(w) else 0.0), bad
