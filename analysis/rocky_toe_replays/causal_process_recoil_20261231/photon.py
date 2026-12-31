import json, math
from itertools import combinations
import numpy as np
from scipy.special import ive,logsumexp

def law(beta,A,resonant):
    t=np.arange(-1000,1001)
    logw=np.log(np.maximum(ive(t,beta),1e-300))
    logw2=np.log(np.maximum(ive(t-1,beta),1e-300))
    l=A*(logw+logw2)/2 if resonant else A*logw
    l-=l.max(); l-=logsumexp(l)
    w=np.exp(l)
    mean=w@t
    var=w@((t-mean)**2)
    assert abs(mean-(.5 if resonant else 0))<1e-13
    if resonant: assert var>=.25-1e-13
    else:
        # compare logs even in exponentially tiny cases
        l2=logsumexp(l[t!=0]+2*np.log(np.abs(t[t!=0])))
        pred=math.log(2)+A*np.log(ive(1,beta)/ive(0,beta))
        if A/beta>10: assert abs(l2-pred)<.02
        return {'log_normalized_variance':float(math.log(A)+l2),
                'log_asymptotic_normalized_variance':float(math.log(A)+pred)}
    return {'normalized_variance':float(A*var),'probability_upper_bound':min(1.,4*beta/A)}
def add(c,k,v):
    c[k]=c.get(k,0)+v
    if c[k]==0:del c[k]
def boundary(C):
    D={}
    for (x,I),w in C.items():
        for j,i in enumerate(I):
            J=I[:j]+I[j+1:]
            y=list(x);y[i]+=1
            add(D,(tuple(y),J),w*(-1)**j)
            add(D,(x,J),-w*(-1)**j)
    return D
def surface(L):
    solid={((x,y,z,0),(0,1,2)):1 for x in range(L) for y in range(L) for z in range(L)}
    S=boundary(solid);assert len(S)==6*L*L and not boundary(S)
    n={}
    for (x,I),s in list(S.items())[:len(S)//2]:
        D=boundary({(x,I+(3,)):1})
        assert len(set(D)&set(S))==1
        n0=-s*D[(x,I)] # orient to -s at the intersection
        for e,v in D.items():add(n,e,n0*v)
    assert not boundary(n)
    assert all(n.get(p,0) in (0,-s) for p,s in S.items())
    assert sum(p in n for p in S)==len(S)//2
    return {'faces':len(S),'nonzero_faces_in_extruded_closed_n':len(n)}
def projector(p):
    a=np.zeros((6,4))
    for i,(j,k) in enumerate(combinations(range(4),2)):
        a[i,k]=p[j];a[i,j]=-p[k]
    q=p@p
    P=a@a.T/q;Q=np.eye(6)-P
    C0=P; Cm=(q*P+np.eye(6))/(q+1)
    I=a.T@C0@a
    assert np.max(np.abs(a.T@Cm@a-I))<1e-13
    assert np.max(np.abs(P@P-P))<1e-13
    return [float(np.linalg.norm(a.T@Cm@a-I)),float(np.trace(np.eye(6)-Cm)/3)]
def main():
    out={'surfaces':{L:surface(L) for L in (1,2,4,6)},
         'laws':{beta:{A:{'zero':law(beta,A,False),'half':law(beta,A,True)}
                         for A in (6,24,96,216,600,2400)} for beta in (2,6,20,100)},
         'current_sector':{str(k):projector(np.array([k,k/2,0.,0.])) for k in (.4,.1,.01,.001)}}
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
