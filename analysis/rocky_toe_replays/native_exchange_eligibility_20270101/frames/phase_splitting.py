"""Actual native charge-four vacuum: exact perturbative logical force under chart fields."""
import itertools as it,json,math
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import numpy as np
from cayley_u1 import matrices
from phase_frames import reduce_col
from cayley_winding import forms

def matrixfrac(A,den):
    return [[str(F(int(x),int(den))) for x in row]for row in A]
def main():
    _,H,num,Q16,_=matrices()
    ids=np.flatnonzero(num==4);H=H[np.ix_(ids,ids)].real.astype(np.int64);I=np.eye(len(ids),dtype=np.int64)
    E=sorted(set(np.round(np.linalg.eigvalsh(H)).astype(int)));assert E==[-24,-12,4]
    G=(H+12*I)@(H-4*I)
    Q=Q16[np.ix_(ids,ids)].real.astype(np.int64)
    B0=np.array([reduce_col((16*I-Q)@G),reduce_col(Q@G)]).T
    B=B0@np.array([[1,1],[1,-1]],int)//2
    assert np.array_equal(B.T@B,14*np.eye(2))
    # R = P_-12/12 + P_4/28; common exact denominator.
    mats=[]
    for e in E[1:]:
        A=I.copy();den=e+24
        for z in E:
            if z!=e:A=A@(H-z*I);den*=e-z
        mats.append((A,int(den)))
    d=math.lcm(*(abs(z[1])for z in mats))
    R=sum(A*(d//v)for A,v in mats)
    # reduce common gcd for manageable integer products
    g=math.gcd(d,math.gcd(*map(int,R.ravel())));R=R//g;d//=g
    P=G//1
    assert np.array_equal(R@B,np.zeros_like(B))
    # operator V = half integer (2 N_S-|S|), normalized B / sqrt(14).
    # use arbitrary Python integers to avoid 4th-order overflow.
    B=B.astype(object);R=R.astype(object)
    n=np.array([[(s>>(7-i))&1 for s in ids]for i in range(8)],dtype=object)
    cases=[];summary={}
    selected=set(forms()[0])|set(forms()[1])
    for k in range(1,5):
        stats=Counter()
        for S in it.combinations(range(8),k):
            V=2*n[list(S)].sum(axis=0)-k
            W=V[:,None]*B
            assert np.count_nonzero(B.T@W)==0
            X=R@W
            A2=W.T@X;e2=F(-int(A2[0,0]),14*4*d)
            assert np.array_equal(A2,np.eye(2,dtype=object)*A2[0,0])
            A3=X.T@(V[:,None]*X)
            K3=[[F(int(x),14*8*d*d)for x in row]for row in A3]
            is3=(K3[0][0]!=K3[1][1]or K3[0][1]!=0)
            Vx=V[:,None]*X
            A4=Vx.T@R@Vx
            norm=X.T@X
            K4=[[ -F(int(A4[i,j]),14*16*d**3)-e2*F(int(norm[i,j]),14*4*d*d)for j in range(2)]for i in range(2)]
            is4=(K4[0][0]!=K4[1][1]or K4[0][1]!=0)
            stats[(bool(is3),bool(is4))]+=1
            if k==4 or is3 or is4:cases.append({'sites':S,'native_quadric':S in selected,'e2':str(e2),'K3':[[str(v)for v in r]for r in K3],'K4':[[str(v)for v in r]for r in K4]})
        summary[k]=[[list(key),v]for key,v in stats.items()]
    assert summary=={1:[[[True,False],8]],2:[[[True,False],28]],3:[[[True,False],56]],4:summary[4]}
    assert sorted(x[1]for x in summary[4])==[28,42]
    for r in cases:
        k=len(r['sites']);K3=r['K3'];K4=r['K4']
        if k<4:
            assert K3[0][1]=={1:'-1/18816',2:'-1/16464',3:'-5/131712'}[k]
        elif r['native_quadric']:
            assert abs(F(K4[0][0])-F(K4[1][1]))==F(5,38416)
        else:assert K4[0][0]==K4[1][1] and K4[0][1]=='0'
    # numerical controls for representative exact perturbative splittings.
    controls=[];seen=set()
    for r in cases:
        signature=(len(r['sites']),r['native_quadric'],str(r['K4']))
        if signature in seen:continue
        seen.add(signature)
        V=np.array([float((2*n[list(r['sites'])].sum(axis=0)-4)[i])/2 for i in range(len(ids))])
        K3=np.array([[float(F(x))for x in row]for row in r['K3']]);K4=np.array([[float(F(x))for x in row]for row in r['K4']])
        for t in (.1,.2,.4):
            e=np.linalg.eigvalsh(H+t*np.diag(V))[:2]
            gap=float(e[1]-e[0]);pred=np.linalg.eigvalsh(t**3*K3+t**4*K4)
            predicted=float(pred[1]-pred[0])
            if predicted>1e-10:assert abs(gap/predicted-1)<.01
            else:assert gap<1e-10
            controls.append({'sites':r['sites'],'t':t,'gap':gap,'predicted':float(pred[1]-pred[0])})
    out={'R_denominator':d,'case_counts':summary,'split_controls':cases,'spectral_controls':controls}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('RESULT',summary)
    for s in cases[:8]:print(s)
if __name__=='__main__':main()
