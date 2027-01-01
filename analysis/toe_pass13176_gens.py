"""Pass 13176: the eight turns of SU(3) (as in toe_pass13175_stabil.py, without its output) and names of laws by number of generators (colour included)."""
import numpy as np
def gm():
    G = []
    for i in range(3):
        for j in range(i + 1, 3): a = np.zeros((3, 3), complex); a[i, j] = a[j, i] = 1; b = np.zeros((3, 3), complex); b[i, j] = -1j; b[j, i] = 1j; G += [a / 2, b / 2]
    return G + [np.diag([1, -1, 0]) / 2 + 0j, np.diag([1, 1, -2]) / np.sqrt(12) + 0j]
T = gm(); NAME = {16: "SU(3)xSU(3) joint left-right", 15: "SU(3)xSU(2)xSU(2)xU(1)", 12: "SU(3)xSU(2)xU(1)", 10: "SU(3)xU(1)xU(1)", 11: "SU(3)xSU(2)", 9: "SU(3)xU(1)", 8: "SU(3)"}
