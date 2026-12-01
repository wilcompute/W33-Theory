"""Canonical mixed perturbation series of exact two-vertex triple orbit through degree six."""
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201c_mixed_microscopic_triple.py'
exec(compile(f.read_text().split('rows=[]')[0],str(f),'exec'))
from fractions import Fraction
order=6
id9=np.eye(9);base=np.zeros((N,9),complex);base[low]=id9
inv=np.divide(1.,diag,out=np.zeros(N),where=diag>0)
Va=lambda Y:-Y[P[:12]].sum(0)
Vb=lambda Y:-(F[:,:,None]*Y[P[12:]]).sum(0)
def indices(k):return [(a,k-a) for a in range(k+1)]
chi={(0,0):base};HB={};S={}
for k in range(1,order+1):
    for i,j in indices(k):
        Y=np.zeros_like(base)
        if i:Y+=Va(chi[i-1,j])
        if j:Y+=Vb(chi[i,j-1])
        HB[i,j]=Y[low].copy()
        W=-Y
        for (a,b),H in HB.items():
            if a<=i and b<=j and (i-a,j-b)!=(0,0) and (i-a,j-b) in chi:
                W+=chi[i-a,j-b]@H
        chi[i,j]=inv[:,None]*W
for k in range(1,order+1):
    for i,j in indices(k):
        Z=np.zeros((9,9),complex)
        for (a,b),Y in chi.items():
            if a<=i and b<=j:Z+=Y.conj().T@chi[i-a,j-b]
        S[i,j]=Z
def mul(A,B):
    out={}
    for (i,j),a in A.items():
        for (k,l),b in B.items():
            if i+j+k+l<=order:
                key=(i+k,j+l);out[key]=out.get(key,0)+a@b
    return out
def binpow(s,p):
    out={(0,0):id9.copy()};power=out.copy();c=1.
    for k in range(1,order+1):
        power=mul(power,s);c*= (p-k+1)/k
        for key,val in power.items():out[key]=out.get(key,0)+c*val
    return out
HC=mul(mul(binpow(S,.5),HB),binpow(S,-.5));rows=[]
for k in range(1,order+1):
    for i,j in indices(k):
        H=HC[i,j];assert np.linalg.norm(H-H.conj().T)<1e-8
        c=np.trace(H).real/9;H=H-c*id9
        gm=-np.vdot(A,H).real/np.vdot(A,A).real;J=-np.vdot(B,H).real/np.vdot(B,B).real
        res=H+gm*A+J*B
        if max(abs(c),abs(gm),abs(J),np.linalg.norm(res,2))<1e-10:continue
        rat=lambda v:str(Fraction(float(v)).limit_denominator(10**7))
        # complete two-qutrit Pauli coefficients
        pp=[]
        for a in range(3):
            for b in range(3):
                for d in range(3):
                    for e in range(3):
                        if not(a or b or d or e):continue
                        op=np.kron(np.linalg.matrix_power(Q,a)@np.linalg.matrix_power(T,b),np.linalg.matrix_power(Q,d)@np.linalg.matrix_power(T,e))
                        z=np.vdot(op,res)/9
                        if abs(z)>1e-9:pp.append([a,b,d,e,rat(z.real),rat(z.imag)])
        row=dict(gPower=i,hPower=j,scalar=rat(c),gm=rat(gm),J=rat(J),otherNorm=float(np.linalg.norm(res,2)),otherPaulis=pp)
        rows.append(row);print(json.dumps(row),flush=True)
D=json.loads((root/'data/toe_20261201c_mixed_microscopic_triple.json').read_text());compare=[]
for r in D['rows']:
    g=r['h']*r['onsite_scale'];h=r['h'];H=sum(g**i*h**j*v for (i,j),v in HC.items());H-=np.trace(H)/9*id9
    gm=-np.vdot(A,H).real/np.vdot(A,A).real;J=-np.vdot(B,H).real/np.vdot(B,B).real
    compare.append(dict(h=h,scale=r['onsite_scale'],gm=float(gm),J=float(J),gmRelativeError=float(abs(gm-r['gm'])/abs(r['gm'])),JRelativeError=float(abs(J-r['J'])/abs(r['J']))))
out=dict(rows=rows,compare=compare,scope='Canonical Hermitian Bloch effective Hamiltonian series through total degree6 on actual 6561-state restricted microscopic orbit. Numeric coefficient extraction and rational reconstruction, not symbolic rational proof; convergence not guaranteed at strong coupling. No all-channel full microscopic lattice.')
print(json.dumps(compare),flush=True)
(root/'data/toe_20261201c_mixed_SW6.json').write_text(json.dumps(out,indent=2)+'\n')
