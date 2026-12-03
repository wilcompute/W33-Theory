#!/usr/bin/env python3
"""Supplied free TT benchmark: local double curl has rank-two pole and |k|^3 residue."""
import numpy as np
def cross(s):
    x,y,z=s
    return np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
def area_tensor(a,b):
    return np.outer(a,b)
def run(q,direction):
    p=q*np.array(direction)/np.linalg.norm(direction)
    s=2*np.sin(p/2)
    w=np.linalg.norm(s)
    n=s/w
    ref=np.eye(3)[np.argmin(abs(n))]
    a=np.cross(n,ref)
    a/=np.linalg.norm(a)
    b=np.cross(n,a)
    h=np.array([(area_tensor(a,a)-area_tensor(b,b))/np.sqrt(2),
                (area_tensor(a,b)+area_tensor(b,a))/np.sqrt(2)])
    D=cross(s)
    for v in np.eye(3):
        gauge=area_tensor(s,v)+area_tensor(v,s)
        assert np.max(abs(D@gauge@D.T))<1e-12
    pol=np.array([(D@H@D.T).flatten() for H in h])
    residue=pol.T@pol/(2*w)
    vals=np.linalg.eigvalsh(residue)
    assert np.max(abs(vals[:-2]))<1e-12
    assert np.allclose(vals[-2:]/w**3,[.5,.5],rtol=1e-12,atol=1e-12)
    return w,vals[-1]/q**3
for d in [(1,0,0),(1,1,1),(1,2,3)]:
    for i in range(4,10):
        q=2*np.pi/2**i
        w,Z=run(q,d)
        print(d,i,"pole/q",w/q,"curvature residue/q³",Z)
