"""One-plaquette transfer spectrum of S(U(3)xU(2)), normalized Haar quadrature."""
import numpy as np
import json, pathlib
from itertools import product

def quadrature(n):
    # Integrate SU(3) and SU(2) eigenangles with Weyl densities, plus central angle.
    theta=2*np.pi*np.arange(n)/n
    a,b=np.meshgrid(theta,theta,indexing='ij')
    x=np.stack([np.exp(1j*a),np.exp(1j*b),np.exp(-1j*(a+b))],axis=-1).reshape(-1,3)
    wx=np.prod([abs(x[:,i]-x[:,j])**2 for i,j in [(0,1),(0,2),(1,2)]],axis=0)/6/n**2
    y=np.stack([np.exp(1j*theta),np.exp(-1j*theta)],axis=-1)
    wy=abs(y[:,0]-y[:,1])**2/2/n
    z=np.exp(2j*np.pi*np.arange(4*n)/(4*n))
    A=x.sum(axis=-1)[:,None]*z[None,:]**-2
    B=y.sum(axis=-1)[:,None]*z[None,:]**3
    labels=['A_fund','B_fund','detB','quark_doublet','A_adj','B_adj','cross_ABstar']
    assert abs(wx.sum()-1)<1e-12 and abs(wy.sum()-1)<1e-12
    def calc(beta):
        wa=wx[:,None]*np.exp(beta*(A.real-3))
        wb=wy[:,None]*np.exp(beta*(B.real-2))
        za=wa.sum(axis=0); zb=wb.sum(axis=0)
        aa=(wa*A).sum(axis=0); bb=(wb*B).sum(axis=0)
        adjA=(wa*(abs(A)**2-1)).sum(axis=0)
        adjB=(wb*(abs(B)**2-1)).sum(axis=0)
        total=(za*zb).sum()
        return np.array([(aa.real*zb).sum()/3,(bb.real*za).sum()/2,
             (za*zb*(z**6).real).sum(),(aa*bb).real.sum()/6,
             (adjA*zb).sum()/8,(adjB*za).sum()/3,(aa*bb.conj()).real.sum()/6])/total
    return calc,labels

def main():
    calc,labels=quadrature(72); calc2,_=quadrature(96)
    bs=[.002,.01,.05,.1,.25,.5,1,1.5,2,4,8,16,32,64]
    rows=[]
    for b in bs:
        v=calc(b);v2=calc2(b)
        assert np.max(abs(v-v2))<2e-6
        assert np.all(v>0) and np.all(v<1)
        rows.append({'beta':b,'transfer_eigenvalues':dict(zip(labels,v2.tolist())),'string_tensions':dict(zip(labels,(-np.log(v2)).tolist())),'quadrature_difference':float(max(abs(v-v2)))})
    # strong-coupling coefficients: char detB first appears in wedge^2 B of B^2;
    # real character e^ etc coefficient beta^2/8.
    v=calc2(.002)
    assert abs(v[0]/.002-1/6)<1e-4 and abs(v[1]/.002-1/4)<1e-4
    assert abs(v[2]/.002**2-1/8)<1e-4
    # root crossings, with same group and one coupling.
    from scipy.optimize import brentq
    roots={labels[i]:brentq(lambda b:calc2(b)[2]-calc2(b)[i],.05,8) for i in [0,1]}
    # Trace metric Casimirs (orthonormal Hermitian Lie basis).
    cas=[14/5,9/5,6/5,21/5,6,4,5]
    # Q has SU3+SU2+ central charge1, C=8/3+3/2+1/30=21/5
    asymp=(-2*64*np.log(calc2(64))).tolist()
    # Schur multipliers on operators of C^3 direct-sum C^2.
    # Normalized Choi partial transpose consists of symmetric/antisymmetric
    # intra-block pieces and 6 cross pairs with eigenvalues +/- cross/5.
    def negativity(v):
        a,b,c=v[4],v[5],v[6]
        return 3*max(0,(4*a-1)/15)+max(0,(3*b-1)/10)+6*c/5
    for row in rows:
        v=np.array([row['transfer_eigenvalues'][l] for l in labels])
        row['channel_negativity']=negativity(v)
        # explicit Choi partial transpose check
        d=5; J=np.zeros((d*d,d*d))
        for i in range(d):
            for j in range(d):
                B=np.zeros((d,d))
                if (i<3)==(j<3):
                    start,sz,lam=(0,3,v[4]) if i<3 else (3,2,v[5])
                    B[i,j]=lam
                    if i==j: B[start:start+sz,start:start+sz]+=np.eye(sz)*(1-lam)/sz
                else:B[i,j]=v[6]
                J[i*d:(i+1)*d,j*d:(j+1)*d]=B/d
        eig=np.linalg.eigvalsh(J.reshape(d,d,d,d).transpose(0,3,2,1).reshape(d*d,d*d))
        assert abs(-eig[eig<0].sum()-row['channel_negativity'])<1e-12
    roots['A_block_EB']=brentq(lambda b:calc2(b)[4]-1/4,.05,8)
    roots['B_block_EB']=brentq(lambda b:calc2(b)[5]-1/3,.05,8)
    out={'scope':'pure 1+1D open planar Wilson model; no 3+1 phase claims','labels':labels,'rows':rows,'detB_crossings':roots,'trace_metric_casimirs':dict(zip(labels,cas)),'twice_beta_tensions_at_64':dict(zip(labels,asymp))}
    print(json.dumps(out,indent=2))
if __name__=='__main__': main()
