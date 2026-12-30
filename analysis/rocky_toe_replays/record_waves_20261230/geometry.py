"""Mixed Clifford pointer exchange geometry, reproducible numerical checks."""
import itertools, json, numpy as np
from pathlib import Path
I=np.eye(2,dtype=complex); X=np.array([[0,1],[1,0]],complex); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1]).astype(complex)
G=[np.kron(X,I),np.kron(Y,I),np.kron(Z,X),np.kron(Z,Y)]
I4=np.eye(4,dtype=complex)
C=G[0]@G[1]@G[2]@G[3]
gam=[1j*g@C for g in G]+[C]
pairs=list(itertools.combinations(range(5),2))
T=[1j*gam[a]@gam[b] for a,b in pairs]
E=[]
for a,b in pairs:
    e=np.zeros((5,5)); e[a,b]=1;e[b,a]=-1;E.append(e)
E=np.array(E)
T=np.array(T)
B=[1j*G[i]@G[j] for i,j in itertools.combinations(range(4),2)]
P=[(I4+g)/2 for g in G]
sig=[p/2 for p in P]
def H(A):
    return sum(A[a,b]*T[k] for k,(a,b) in enumerate(pairs))
def J(A):
    return sum((np.trace(A@T[k])/4).real*E[k] for k in range(10))
def rho(A):return (I4+H(A))/4
def coeff(A):return np.array([A[a,b] for a,b in pairs])
def radii(A):return np.linalg.svd(A,compute_uv=False)[[0,2]]
def bracket(A,B):return A@B-B@A
def ex(r,s,t,phase=1):
    return (1-t)*r+t*s+phase*1j*np.sqrt(t*(1-t))*bracket(s,r)
def exj(A,B,t,phase=1):
    return (1-t)*A+t*B-phase*np.sqrt(t*(1-t))/2*bracket(B,A)
def p(r,i):return np.trace(r@P[i]).real
SW=np.zeros((16,16),complex)
for i,j in itertools.product(range(4),repeat=2):SW[j*4+i,i*4+j]=1
rng=np.random.default_rng(33073)
def err(A,B):return float(np.max(np.abs(A-B)))
lie=max(err(bracket(T[i],T[j]),2j*H(bracket(E[i],E[j]))) for i,j in itertools.product(range(10),repeat=2))
orth=err(np.einsum('aij,bji->ab',T,T),4*np.eye(10))
assert lie<1e-12 and orth<1e-12
out={'lie_brackets':100,'max_lie_residual':lie,'max_orthogonality_residual':orth}
max_eig=max_exchange=max_fullswap=max_recover=max_blind=max_contraction=0.
min_eig=1.
census={'positive':0,'nonpositive':0}
for it in range(1000):
    A=np.einsum('k,kij->ij',rng.normal(size=10),E)
    A*=rng.uniform(0,1.8)/sum(radii(A))
    a,b=radii(A)
    actual=np.linalg.eigvalsh(rho(A))
    pred=np.sort([(1+u*a+v*b)/4 for u,v in itertools.product([-1,1],repeat=2)])
    max_eig=max(max_eig,err(actual,pred))
    assert (min(actual)>=0)==(a+b<=1)
    census['positive' if min(actual)>=0 else 'nonpositive']+=1
    A/=max(1,a+b+1e-12)
    n=rng.normal(size=4);n/=np.linalg.norm(n)
    s=(I4+sum(n[i]*G[i] for i in range(4)))/4
    K=J(4*s-I4)
    t=rng.uniform(.02,.98);sign=rng.choice([-1,1])
    actual=ex(rho(A),s,t,sign)
    pred=rho(exj(A,K,t,sign))
    max_exchange=max(max_exchange,err(actual,pred))
    min_eig=min(min_eig,float(np.linalg.eigvalsh(actual)[0]))
    U=np.sqrt(1-t)*np.eye(16)+sign*1j*np.sqrt(t)*SW
    full=U@np.kron(rho(A),s)@U.conj().T
    max_fullswap=max(max_fullswap,err(actual,np.trace(full.reshape(4,4,4,4),axis1=1,axis2=3)))
    xx=[2*p(rho(A),i)-1 for i in range(4)]
    bb=[]
    for i,j in itertools.combinations(range(4),2):
        pp=p(ex(rho(A),sig[i],t),j)
        bb.append(4*((1-t)*p(rho(A),j)+t/2-pp)/np.sqrt(t*(1-t)))
    truth=[np.trace(rho(A)@g).real for g in G+B]
    max_recover=max(max_recover,err(np.array(xx+bb),np.array(truth)))
    # Arbitrary components in orthogonal five-dimensional complement
    D=sum(rng.normal()*g for g in gam); D*=.8/np.linalg.norm(D,2)
    rp=(I4+D)/4; rm=(I4-D)/4
    for j in range(4):
        z=rng.uniform(.02,.98); ni=rng.normal(size=4);ni/=np.linalg.norm(ni)
        si=(I4+sum(ni[i]*G[i] for i in range(4)))/4
        rp=ex(rp,si,z);rm=ex(rm,si,z)
    max_blind=max(max_blind,max(abs(p(rp,j)-p(rm,j)) for j in range(4)))
    L=np.column_stack([coeff(exj(e,K,t)-t*K) for e in E])
    observed=np.linalg.norm(L,2)
    predicted=np.sqrt((1-t)*(1-.75*t))
    max_contraction=max(max_contraction,abs(observed-predicted))
assert max(max_eig,max_exchange,max_fullswap,max_recover,max_blind,max_contraction)<1e-12
assert min_eig>-1e-13
out.update({'samples':1000,'positivity_census':census,'max_eigenvalue_residual':max_eig,'max_exchange_residual':max_exchange,'max_fullswap_residual':max_fullswap,'min_output_eigenvalue':min_eig,'max_reconstruction_residual':max_recover,'blind_sequences':1000,'blind_sequence_depth':4,'max_blind_contrast':max_blind,'max_contraction_residual':max_contraction,'sample_t_0p75_contraction':np.sqrt(7)/8})
rplus=ex(sig[0],sig[1],.5,1)
rminus=ex(sig[0],sig[1],.5,-1)
assert all(p(rplus,j)==p(rminus,j) for j in range(4))
readplus=p(ex(rplus,sig[0],.5),1)
readminus=p(ex(rminus,sig[0],.5),1)
assert abs(readplus-readminus-1/16)<1e-15
out['orientation_witness']={'passive_contrast':0,'active_contrast':readplus-readminus,'active_plus':readplus,'active_minus':readminus}
r3=ex(ex(sig[0],sig[1],.5),sig[2],.5)
j3=J(4*r3-I4)
a,b=radii(j3)
truth=[(np.sqrt(35)+np.sqrt(19))/16,(np.sqrt(35)-np.sqrt(19))/16]
assert err(np.asarray([a,b]),np.asarray(truth))<1e-15
assert abs(a*b-1/16)<1e-15
out['rank_four_witness']={'skew_matrix':j3.tolist(),'radii':[float(a),float(b)],'radius_product':float(a*b)}
print(json.dumps(out,indent=2))
