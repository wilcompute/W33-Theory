"""Local projector prefix selector and parity-even exact coherent geometry walk."""
import numpy as np,json
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
def P(j):return j*(3*j+1)//2
def legal_lengths(L,rail):
    return [k for k in range(L+1) if P(k if rail==0 else -k)%2==0]
def bits(x,L):return [(x>>i)&1 for i in range(L)]
def violation(e,f,L):
    return (sum(1 for a,b in zip(e,e[1:]) if a==0 and b==1)+sum(1 for a,b in zip(f,f[1:]) if a==0 and b==1)+e[0]*f[0])
def W(e,f):
    return sum((3*i+2)*x for i,x in enumerate(f))+sum((3*i+1)*x for i,x in enumerate(e))
def moves(mask,L):
    f=bits(mask,L);e=bits(mask>>L,L);out=[]
    for rail,s,o in [(0,f,e),(1,e,f)]:
        lens=legal_lengths(L,rail)
        for k,end in zip(lens,lens[1:]):
            if k==0 and o[0] or k>0 and not s[k-1]:continue
            if end<L and s[end]:continue
            if not (all(s[k:end]) or not any(s[k:end])):continue
            x=mask^(((1<<(end-k))-1)<<(rail*L+k))
            out.append(x)
    return out
def label(e,f):
    assert not (sum(e) and sum(f))
    return sum(f)-sum(e)
U=9.;J=1.;data=[];checks=0;edges=0;parity=0
for L in [1,2,3,4,5,6,7,8]:
    low=[];bad=[];maps={};rows=[];cols=[];vals=[]
    for mask in range(1<<(2*L)):
        f=bits(mask,L);e=bits(mask>>L,L);b=violation(e,f,L);nxt=moves(mask,L)
        assert len(nxt)<=2*b+4
        if not b:
            assert W(e,f)==P(label(e,f));low.append(mask)
        else:bad.append(mask)
        for t in nxt:
            assert mask in moves(t,L);nf=bits(t,L);ne=bits(t>>L,L);nb=violation(ne,nf,L)
            assert (b==0)==(nb==0)
            assert (W(e,f)-W(ne,nf))%2==0
            edges+=1
        checks+=1
    # H_sel has zero in both parity sectors; legal walk restrict even W
    low=[x for x in low if W(bits(x>>L,L),bits(x,L))%2==0]
    low=sorted(low,key=lambda x:label(bits(x>>L,L),bits(x,L)))
    lab=[label(bits(x>>L,L),bits(x,L)) for x in low]
    assert lab==[j for j in range(-L,L+1) if P(j)%2==0]
    for i,mask in enumerate(low):
        assert set(moves(mask,L))==set(low[max(0,i-1):i]+low[i+1:i+2])
    gap=None
    if L<=5 and bad:
        ix={x:i for i,x in enumerate(bad)}
        for m in bad:
            i=ix[m];rows.append(i);cols.append(i);vals.append(U*violation(bits(m>>L,L),bits(m,L),L))
            for t in moves(m,L):rows.append(i);cols.append(ix[t]);vals.append(-J)
        mat=coo_matrix((vals,(rows,cols)),shape=(len(bad),len(bad))).tocsr()
        gap=float(mat.toarray()[0,0]) if len(bad)==1 else float(eigsh(mat,k=1,which='SA',return_eigenvectors=False)[0])
        assert gap>=U-6*J-1e-8
    # For 3L physical bits the H-mode penalties factor independently (any H defect raises U).
    data.append({'L':L,'all_bitsets':1<<(3*L),'two_rail_states':1<<(2*L),'even_genus_labels':lab,'even_genus': [P(j)//2 for j in lab], 'min_illegal_energy':gap,'legal_band_min':-2*J*np.cos(np.pi/(len(lab)+1)),'legal_band_max':2*J*np.cos(np.pi/(len(lab)+1))})
print(json.dumps({'checked_two_rail_configurations':checks,'directed_move_checks':edges,'penalty':U,'hop':J,'analytic_uniform_legal_illegal_band_separation':U-8*J,'data':data},indent=2))
