"""Exact physical-U(1) Cayley twirl and strong charged mode.
Run standalone; signed toroidal Cayley support comes from same-directory cayley_winding.
"""
import itertools as it
from collections import Counter
from functools import reduce
from pathlib import Path
import json,numpy as np
from cayley_winding import forms

N=8;D=1<<N
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1,-1]);I2=np.eye(2)
I=np.eye(D);kron=lambda l:reduce(np.kron,l)
def matrices():
    A,B,*_=forms();S={**A,**B};gamma=[kron([Z]*i+[p]+[I2]*(7-i))for i in range(8) for p in (X,Y)]
    H=np.zeros((D,D),complex);H4=H.copy()
    def op(ids):return reduce(np.matmul,[gamma[p] for p in ids])
    # Charge-preserving twirl of two ordinary Cayley parents:
    # 4*mean(H) has weights 3 on pure copy quartics and 1 on mixed 2+2 quartics.
    for Q,w in S.items():
        for c in (0,1):
            T=op([2*i+c for i in Q]);H+=w*T;H4+=3*w*T
        for mask in it.combinations(range(4),2):
            T=op([2*i+int(k in mask) for k,i in enumerate(Q)]);H4+=w*T
    num=np.array([i.bit_count() for i in range(D)],int)
    Htw=H.copy();Htw[num[:,None]!=num[None,:]]=0
    assert np.array_equal(H4,4*Htw)
    # Independent direct normal-ordered Fock expansion: exactly six two-particle
    # transfers per four-distinct-mode term; no contractions or one-body terms.
    pair=np.zeros_like(H)
    direct_terms=0
    for Q,w in S.items():
        for creates in it.combinations(range(4),2):
            for src in range(D):
                dst=src;sign=1
                for j in range(3,-1,-1):
                    i=Q[j];bit=1<<(7-i);is_create=j in creates
                    if bool(dst&bit)==is_create:break
                    sign*=(-1)**((dst>>(8-i)).bit_count())
                    dst^=bit
                else:pair[dst,src]+=2*w*sign
            direct_terms+=1
    assert direct_terms==168 and np.array_equal(pair,Htw)
    assert np.array_equal(pair,pair.conj().T)
    A0=sum(gamma[::2]);B0=sum(gamma[1::2])
    assert np.array_equal(A0@A0,8*I) and np.array_equal(B0@B0,8*I)
    assert np.array_equal(A0@B0+B0@A0,np.zeros_like(I))
    for N0 in (A0,B0):
        assert np.array_equal(H@N0,N0@H)
        assert np.array_equal(Htw@N0,N0@Htw)
    # 16*N0occ integer Gaussian matrix; all products below exact.
    C2=A0+1j*B0 # normalized c0=C2/sqrt(32)
    occ16=8*I+1j*A0@B0
    assert np.array_equal(occ16@occ16,16*occ16)
    assert np.array_equal(occ16,C2.conj().T@C2/2)
    assert np.array_equal(Htw@occ16,occ16@Htw)
    assert np.array_equal(occ16*num[None,:],num[:,None]*occ16)
    assert np.array_equal(C2*num[None,:]-num[:,None]*C2,C2)
    return H,Htw,num,occ16,C2

if __name__=='__main__':
    H,T,num,Q16,C2=matrices()
    # Print algebraic data; exact projectors.
    evals=[-24,-12,-8,0,4]
    product=I.copy()
    for e in evals:product=product@(T-e*I)
    assert np.count_nonzero(product)==0
    rows=[]
    for e in evals:
        p=I.copy();den=1
        for d in evals:
            if d!=e:p=p@(T-d*I);den*=e-d
        a=np.diag(p);b=np.diag(p@Q16)
        count=[]
        for q in range(9):
            j=num==q;ra=int(a[j].sum().real);rb=int(b[j].sum().real)
            assert ra%den==0 and rb%(16*den)==0
            u1=rb//(16*den);u0=ra//den-u1
            if u0 or u1:count.append([q,u0,u1])
        rows.append(dict(energy=e,multiplicity=sum(r[1]+r[2] for r in count),charge_occupancy_counts=count))
    assert rows[0]['charge_occupancy_counts']==[[3,1,0],[4,1,1],[5,0,1]]
    assert sum(r['multiplicity'] for r in rows)==256
    oldcomm=H*num[None,:]-num[:,None]*H
    out=dict(modes=8,old_charge_commutator_squared=int(np.vdot(oldcomm,oldcomm).real),twirled_charge_commutator_zero=True,
             exact_uniform_CAR_and_U1_covariance=True,spectrum=rows,ground_degeneracy=4,environment_charges=[3,4],gap=12,
             quartic_terms_before=56,quartic_terms_after=224,physical_two_particle_transfer_terms=168,hermitian_transfer_pairs=84,twirl_coefficients={'pure':'3/4','mixed':'1/4'},
             exact_charge_split='Q = c0^dagger c0 + Q_perp')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(out)
