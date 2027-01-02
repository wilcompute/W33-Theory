"""Rational Whitney energy-current versus actual geometric shift flux test."""
from fractions import Fraction as F
from pathlib import Path
import itertools as it,json,math,collections
import numpy as np
import sympy as s

def cross(a,b):return s.Matrix(a).cross(s.Matrix(b))
def dot(a,b):return s.Matrix(a).dot(s.Matrix(b))
def sub(a,b):return s.Matrix(a)-s.Matrix(b)
def flatten(A):return s.Matrix(A.rows*A.cols,1,list(A))
def rank(A):return A.to_DM().rank()
def data(v,t,vertex=None):
    p=[s.Matrix(v[i]) for i in t];a,b,c=[p[i]-p[0] for i in (1,2,3)];det=a.dot(b.cross(c));assert det
    g=[b.cross(c)/det,c.cross(a)/det,a.cross(b)/det];g=[-sum(g,s.zeros(3,1))]+g;vol=abs(det)/6
    ee=list(it.combinations(range(4),2));m=s.zeros(6);k=s.zeros(6)
    for a,(i,j) in enumerate(ee):
        for b,(u,w) in enumerate(ee):
            def q(z,l):
                if vertex is None:return vol*(1+int(z==l))/20
                return vol*math.prod(math.factorial(n)for n in collections.Counter([z,l,vertex]).values())/120
            m[a,b]=q(i,u)*g[j].dot(g[w])-q(i,w)*g[j].dot(g[u])-q(j,u)*g[i].dot(g[w])+q(j,w)*g[i].dot(g[u])
            k[a,b]=4*vol*g[i].cross(g[j]).dot(g[u].cross(g[w]))/(1 if vertex is None else 4)
    return [(t[i],t[j]) for i,j in ee],m,k,g

