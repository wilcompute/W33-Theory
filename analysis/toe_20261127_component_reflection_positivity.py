"""Reflection witnesses on simple regular flat-cover graphs."""
import json
from math import acosh, exp, expm1, log

import numpy as np


def glued_laplacian(first, second, length):
    """Glue two pairs of paths along four labeled endpoint vertices."""
    n = 4+4*(length-1)
    laplacian = np.zeros((n,n))
    vertex = 4
    for half in (first,second):
        for a,b in half:
            path = [a,*range(vertex,vertex+length-1),b]
            vertex += length-1
            for u,v in zip(path,path[1:]):
                laplacian[u,u] += 1
                laplacian[v,v] += 1
                laplacian[u,v] -= 1
                laplacian[v,u] -= 1
    return laplacian


def cross_section_spectrum(sides):
    eigenvalues = np.array([0.])
    for n in sides:
        axis = 2-2*np.cos(2*np.pi*np.arange(n)/n)
        eigenvalues = (eigenvalues[:,None]+axis).ravel()
    return eigenvalues


def log_weight(eigenvalues,epsilon,delta):
    return float(np.sum(np.log(eigenvalues+epsilon)-np.log(eigenvalues+delta)))


def factor(length, mass):
    # log coth(length * acosh(1+mass/2)), evaluated without overflow.
    y = -2*length*acosh(1+mass/2)
    return float(np.log1p(exp(y))-log(-expm1(y)))


def build():
    a = ((0,2),(1,3))
    b = ((0,3),(1,2))
    rows = []
    for length,sides in [(2,()),(3,(5,)),(4,(5,6)),(3,(5,5,5))]:
        diagonal = np.linalg.eigvalsh(glued_laplacian(a,a,length))
        other_diagonal = np.linalg.eigvalsh(glued_laplacian(b,b,length))
        cross = np.linalg.eigvalsh(glued_laplacian(a,b,length))
        assert np.max(abs(diagonal-other_diagonal))<1e-12
        small = 2-2*np.cos(2*np.pi*np.arange(2*length)/(2*length))
        large = 2-2*np.cos(2*np.pi*np.arange(4*length)/(4*length))
        assert np.allclose(diagonal,np.sort(np.tile(small,2)))
        assert np.allclose(cross,np.sort(large))
        transverse = cross_section_spectrum(sides)
        es_a = np.maximum((diagonal[:,None]+transverse).ravel(),0)
        es_b = np.maximum((cross[:,None]+transverse).ravel(),0)
        for epsilon,delta in ((.001,.1),(.09,.1),(.1,1.)):
            direct = log_weight(es_b,epsilon,delta)-log_weight(es_a,epsilon,delta)
            separate = 2*sum(factor(length,lam+epsilon)-factor(length,lam+delta)
                             for lam in transverse)
            assert abs(direct-separate)<1e-9 and direct>0
            rows.append({"half_path_length":length,"transverse_cycle_lengths":sides,
                         "sites":len(es_a),"epsilon":epsilon,"delta":delta,
                         "normalized_off_diagonal":exp(separate),
                         "normalized_negative_eigenvalue":-expm1(separate),
                         "minimum_uniform_log_weight_change":separate/2})
    return {"status":"PASS","gluing_cases":rows,
            "scope":"Reflection across four interfaces, two path matchings, simple equal-degree flat tori."}


if __name__ == "__main__":
    print(json.dumps(build(),indent=2))
