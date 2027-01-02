"""Covariant conditional-vacuum transport: frustration bounds on a compact cycle."""
from pathlib import Path
import numpy as np,json,math
def test(n,theta,g,delta,phase,mode):
    # Stiff local matter qubit with a conditional ground line of prescribed geometry.
    V=[];U=[]
    for a in range(n):
        phi=2*np.pi*a/n
        v=np.array([np.cos(theta/2),np.exp(1j*phi)*np.sin(theta/2)])
        w=np.array([-np.exp(-1j*phi)*np.sin(theta/2),np.cos(theta/2)])
        V.append(v);U.append(np.column_stack((v,w)))
    P=np.zeros((2*n,n),complex);Hm=np.zeros((2*n,2*n),complex);L=np.zeros_like(Hm)
    for a,v in enumerate(V):
        P[2*a:2*a+2,a]=v;Hm[2*a:2*a+2,2*a:2*a+2]=delta*(np.eye(2)-np.outer(v,v.conj()))
        b=(a+1)%n
        # transport along oriented link a->b. Matched vacuum transport, or true bare shift.
        T=np.exp(1j*phase/n)*(U[b]@U[a].conj().T if mode=='matched' else np.eye(2))
        L[2*a:2*a+2,2*a:2*a+2]+=np.eye(2);L[2*b:2*b+2,2*b:2*b+2]+=np.eye(2)
        L[2*b:2*b+2,2*a:2*a+2]-=T;L[2*a:2*a+2,2*b:2*b+2]-=T.conj().T
    Lp=P.conj().T@L@P
    mu=max(0.,float(np.linalg.eigvalsh(Lp)[0]));Lam=float(np.linalg.eigvalsh(L)[-1])
    E=max(0.,float(np.linalg.eigvalsh(Hm+g*L)[0]))
    lower=mu/(1/g+(math.sqrt(Lam)+math.sqrt(mu))**2/delta)
    upper=g*mu
    assert lower-2e-11<=E<=upper+2e-11
    if mode=='matched':
        exact=2*g*(1-max(np.cos((phase+2*np.pi*np.arange(n))/n)))
        assert abs(E-exact)<2e-11
    else:
        k=np.exp(1j*phase/n)*(np.cos(theta/2)**2+np.sin(theta/2)**2*np.exp(-2j*np.pi/n))
        ex=2-2*max(np.real(k*np.exp(2j*np.pi*np.arange(n)/n)))
        assert abs(ex-mu)<2e-11
    return dict(n=n,theta=theta,g=g,delta=delta,phase=phase,mode=mode,mu=mu,ground=E,lower=lower,upper=upper)
def main():
    rows=[test(n,theta,g,1.,phase,mode)for n in (3,4,7,12,24,48)for theta in (0.,np.pi/3,np.pi/2)for g in (.01,.2)for phase in (0.,np.pi/3,np.pi)for mode in ('bare','matched')]
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(cases=rows,scope='Finite positive conditional matter and compact covariant shift; not a complete dynamical supersymmetric gauge field'),indent=2)+'\n')
    print(len(rows),'checks')
    r=[a for a in rows if a['n']==7 and a['theta']==np.pi/2 and a['g']==.01 and a['phase']==np.pi]
    print(r)
if __name__=='__main__':main()
