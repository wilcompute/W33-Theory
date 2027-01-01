"""Ordinary compact Villain with heavy scalar/Wilson matter: monopole cost bounds.
Proof is volume-uniform; exact (within converged deterministic quadrature) unit-cube control.
"""
from pathlib import Path
import math,json
import numpy as np
from scipy.special import logsumexp
from numpy.polynomial.hermite import hermgauss
from heavy_matter import complex_box, GS, theta_data, bound_scalar, bound_fermion, bound_theta,constants
HERE=Path(__file__).resolve().parent

def monopole_constants(beta,C,penalty=0,D=4,d2norm=None):
    assert beta>2*C>=0 and penalty>=0
    d2norm=4*D if d2norm is None else d2norm
    K=beta-C-C*C/(beta-C)
    a=penalty+4*math.pi**2*K/d2norm
    b=min(2.,a/2.)
    # theta tail bound using n²≥n for n≥1 is simple and rigorous.
    r=math.exp(-(a-b)/2)
    density=2/b*math.log1p(2*r/(1-r))
    return dict(beta=beta,C=C,K_coexact=K,monopole_precision_lower=a,mgf_b=b,D=D,d2_operator_norm_squared_upper=d2norm,
                penalty=penalty,mean_density_upper=density)

def determinants(box,A,k,q,fermion):
    vs,vid,es=box[:3]
    s=4 if fermion else 1;N=len(vs)*s
    H=np.broadcast_to(np.eye(N,dtype=complex),(len(A),N,N)).copy()
    I=np.eye(s)
    for l,(x,a) in enumerate(es):
        y=list(x);y[a]+=1
        i=s*vid[x];j=s*vid[tuple(y)]
        for sg,v,w in ((1,i,j),(-1,j,i)):
            M=I-sg*GS[a] if fermion else I
            H[:,v:v+s,w:w+s]=-k*np.exp(1j*sg*q*A[:,l,None,None])*M[None,:,:]
    sign,logabs=np.linalg.slogdet(H)
    assert max(abs(sign-1))<1e-10
    return logabs

def cube_quad(n,beta,k_s,k_f,q_s,q_f,mu,q_p,C,penalty=0):
    box=complex_box((2,2,2));vs,vid,es,ps,d0,d1,Q,A=box
    d2=np.array([(-1)**next(r for r in range(3) if r not in (a,b))*(1 if x[next(r for r in range(3) if r not in (a,b))] else -1) for x,a,b in ps])
    assert np.max(abs(d2@d1))==0
    assert d2@d2==6
    N=np.zeros(6);N[0]=d2[0]
    assert d2@N==1 and Q.shape[1]==5
    coexact=N-Q@(Q.T@N)
    assert max(abs(coexact-d2/6))<1e-12
    mono=monopole_constants(beta,C,penalty,D=3,d2norm=6)
    nodes,W=hermgauss(n)
    mesh=np.array(np.meshgrid(*([np.arange(n)]*5),indexing='ij')).reshape(5,-1).T
    x=nodes[mesh]*math.sqrt(2/beta);logs=np.log(W[mesh]).sum(axis=1)
    values=[]
    for j in range(3):
        F=x@Q.T+2*math.pi*j*coexact
        links=(x-2*math.pi*j*(Q.T@N))@A.T
        # Same gauge angles yield lifted curvature F mod integer branches.
        assert np.max(abs(links@d1.T+2*math.pi*j*N-F))<1e-10
        parts=[]
        for k in range(0,len(x),256):
            sl=slice(k,k+256);a=links[sl];f=F[sl]
            s=determinants(box,a,k_s,q_s,False);v=determinants(box,a,k_f,q_f,True)
            th=theta_data(f.reshape(-1),mu,q_p)[0].reshape(f.shape)
            parts.extend((logs[sl]+v-s+np.log(th).sum(axis=1)).tolist())
        values.append(float(logsumexp(parts)))
    energies=[beta*np.dot(2*math.pi*j*coexact,2*math.pi*j*coexact)/2+penalty*j*j/2+values[0]-values[j] for j in range(3)]
    for j in range(3):
        lo=mono['monopole_precision_lower']*j*j/2
        hi=(penalty+4*math.pi**2*(beta+C)/6)*j*j/2
        assert lo-1e-10<=energies[j]<=hi+1e-10
    weights=[math.exp(-E) for E in energies]
    density=(2*sum(j*j*weights[j] for j in (1,2)))/(1+2*sum(weights[1:]))
    # Omitted numerator bound: j^2 e^{-a j^2/2}, j>=3. Consecutive ratio <= (4/3)^2 exp(-7a/2).
    a=mono['monopole_precision_lower']
    ratio=(4/3)**2*math.exp(-7*a/2);assert ratio<1
    omitted_num=18*math.exp(-9*a/2)/(1-ratio)
    omitted_den=2*math.exp(-9*a/2)/(1-math.exp(-7*a/2))
    interval=[density/(1+omitted_den),density+omitted_num]
    assert interval[1]<=mono['mean_density_upper']
    return dict(nodes_per_dimension=n,number_nodes=n**5,parameters=mono,relative_logZ_matter=[v-values[0] for v in values],
                effective_monopole_cost=energies,truncated_density=density,density_interval_from_tail=interval)

def main():
    cs=bound_scalar(.04,1);cf=bound_fermion(.01,1);cp=bound_theta(8.,1);C=cs+cf+cp
    theorem=[]
    for beta in (4,8,12,16):
        for M in (0,.5,4):theorem.append(monopole_constants(beta,C,M))
    rows=[cube_quad(n,4,.04,.01,1,1,8.,1,C) for n in (4,6,8)]
    assert abs(rows[-1]['truncated_density']-rows[-2]['truncated_density'])<1e-10
    assert max(abs(a-b) for a,b in zip(rows[-1]['effective_monopole_cost'],rows[-2]['effective_monopole_cost']))<3e-7
    out=dict(theorem=theorem,cube_controls=rows)
    (HERE/'monopole_cost.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('PASS cube',rows[-1]);print('D4 no extra penalty',theorem[6])
if __name__=='__main__':main()
