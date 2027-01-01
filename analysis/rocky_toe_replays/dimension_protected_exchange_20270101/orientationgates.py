"""Transversal diagonal controls on the two-particle chiral family code."""
from itertools import product,combinations
from collections import Counter
from pathlib import Path
import json, numpy as np
words=list(product(range(3),repeat=3));idx={w:i for i,w in enumerate(words)}
V=np.zeros((27,2),complex)
for j in (1,2):
    for a in range(3):V[idx[(a,(a+j)%3,(a+2*j)%3)],j-1]=1/np.sqrt(3)
omega=np.exp(2j*np.pi/3)
# All ternary diagonal phases on 3 sites
hist=Counter()
for t in product(range(3),repeat=9):
    sums=[[sum(t[3*i+(a+i*j)%3] for i in range(3))%3 for a in range(3)] for j in (1,2)]
    if max(len(set(s)) for s in sums)==1:hist[(sums[1][0]-sums[0][0])%3]+=1
assert len(hist)==3 and len(set(hist.values()))==1
Zphys=np.diag([omega**(sum(i*a for i,a in enumerate(w))%3) for w in words])
assert np.max(abs(Zphys@V-V@np.diag([omega**2,omega])))<1e-14
# Swap both occupied labels on all sites, vacuum unchanged.
swap=np.eye(3)[[0,2,1]];PX=np.kron(np.kron(swap,swap),swap)
assert np.max(abs(PX@V-V@np.array([[0,1],[1,0]])))<1e-14
# Corresponding-site controlled qutrit phase. Number is conserved.
V2=np.kron(V,V)
diag=np.array([omega**(sum(a*b for a,b in zip(x,y))%3) for x in words for y in words])
phase=np.array([omega**(2*j*k%3) for j,k in product((1,2),repeat=2)])
assert np.max(abs(diag[:,None]*V2-V2*phase[None,:]))<1e-14
# logical one-site Pauli error stays local; verify two-block KL for
# erasure of both shares in a transversal column, before and after phase.
D=diag[:,None]*V2
maxkl=0;checks=0
for lost in range(3):
    # reshape physical registers into [lost pair; remaining]
    Q=D.reshape((3,)*6+(4,)).transpose([lost,lost+3]+[i for i in range(6) if i not in (lost,lost+3)]+[6]).reshape(9,81,4)
    for a,b in product(range(9),repeat=2):
        res=Q[a].conj().T@Q[b]-(np.eye(4)/9 if a==b else 0)
        maxkl=max(maxkl,float(np.max(np.abs(res))));checks+=1
assert maxkl<1e-14
# A physical FT on each local qutrit gives a logical equatorial trine;
# it changes occupation, so measurement apparatus is supplied.
F=np.array([[omega**(-i*j)/np.sqrt(3) for j in range(3)] for i in range(3)])
A=np.kron(np.kron(F,F),F)@V
effects=np.zeros((3,2,2),complex)
for w,r in zip(words,A):
    if sum(w)%3:
        assert np.linalg.norm(r)<1e-14;continue
    q=(w[1]+2*w[2])%3
    effects[q]+=np.outer(r.conj(),r)
assert np.max(abs(effects.sum(axis=0)-np.eye(2)))<1e-14
assert all(abs(np.linalg.eigvalsh(E)[0])<1e-14 and abs(np.trace(E)-2/3)<1e-14 for E in effects)
# Exact ternary diagonal logical phase space for n blocks:
# supply arbitrary f_i on column symbol tuple, independent of block labels a.
def rank3(A):
 A=A.copy().astype(np.int8)%3;r=0
 for c in range(A.shape[1]):
    p=np.flatnonzero(A[r:,c])
    if not len(p):continue
    k=r+int(p[0]);A[[r,k]]=A[[k,r]];A[r]=(A[r]*A[r,c])%3
    ids=np.flatnonzero(A[r+1:,c])+r+1
    A[ids]=(A[ids]-A[ids,c,None]*A[r])%3
    r+=1
    if r==A.shape[0]:break
 return r
rows=[]
for n in range(1,6):
    d=3**n;A=np.array(list(product(range(3),repeat=n)));J=np.array(list(product((1,2),repeat=n)))
    weights=3**np.arange(n-1,-1,-1)
    C=[];L=[]
    for j in J:
        M=np.zeros((d,3*d),np.int8)
        for i in range(3):M[np.arange(d),i*d+((A+i*j)%3)@weights]=1
        C.append((M[1:]-M[0])%3);L.append(M[0])
    C=np.concatenate(C);L=np.stack(L)
    r=rank3(C);img=rank3(np.concatenate((C,L)))-r
    quadratic=1+n+n*(n-1)//2
    assert img==quadratic
    rows.append(dict(n=n,physical_function_variables=3*d,constraint_rank=r,logical_phase_dimension=img,quadratic_dimension=quadratic))
print(json.dumps(dict(single_block_phase_counts=dict(hist),two_block_kl_checks=checks,two_block_kl_residual=maxkl,logical_two_block_phase_exponents=[2,1,1,2],logical_trine_real=effects.real.tolist(),logical_trine_imag=effects.imag.tolist(),multi_block=rows),indent=2))
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(single_block_phase_counts=dict(hist),two_block_kl_checks=checks,two_block_kl_residual=maxkl,logical_two_block_phase_exponents=[2,1,1,2],logical_trine_real=effects.real.tolist(),logical_trine_imag=effects.imag.tolist(),multi_block=rows),indent=2)+'\n')
