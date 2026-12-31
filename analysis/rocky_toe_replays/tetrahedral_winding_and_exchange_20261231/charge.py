import numpy as np,json,itertools
from scipy.linalg import eigh,expm
from scipy.integrate import solve_ivp
n=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3)
pairs=list(itertools.combinations(range(4),2))
# Orthonormal tangent coordinates at four vertices.
T=np.zeros((12,8))
for i,v in enumerate(n):
 a=np.cross(v,[1,0,0]);a/=np.linalg.norm(a);b=np.cross(v,a);T[3*i:3*i+3,2*i:2*i+2]=np.column_stack([a,b])
J=np.array([(3/4)*(T[3*i:3*i+3].T@n[j]+T[3*j:3*j+3].T@n[i]) for i,j in pairs])
A=np.array([[int(len(set(x)&set(y))==1) for y in pairs] for x in pairs])
assert np.max(abs(4*J@J.T-(4*np.eye(6)-A)))<1e-12
u,s,v=np.linalg.svd(J,full_matrices=True); idx=np.argsort(s[:5]); B=T@v.T[:,idx]; kval=4*s[idx]**2
charge=np.round(2.5*kval-12).astype(int)
assert list(charge)==[-2,-2,-2,3,3]
def dirs(x):
 v=(B@x).reshape(4,3);r=np.linalg.norm(v,axis=1);return np.cos(r)[:,None]*n+np.sinc(r/np.pi)[:,None]*v
def orbital(x):
 d=dirs(x);return np.concatenate([np.ones((4,1))/2,np.sqrt(3)*d/2],axis=1)
def V(x,t,delta=1):
 L=orbital(x);G=L@L.T;return -.5*np.sum(np.sqrt(delta*delta+4*t*t*np.linalg.eigvalsh(G)))
def grad(x,t):
 e=1e-5;return np.array([(V(x+e*d,t)-V(x-e*d,t))/(2*e) for d in np.eye(5)])
def cubic(x,t,delta=1):
 v=(B@x).reshape(4,3);r=np.sum(v*v,axis=1)
 G1=.75*(n@v.T+v@n.T);G2=.75*(v@v.T-.5*(r[:,None]+r[None,:])*(n@n.T))
 d=delta*delta+4*t*t
 return 2*t**4/d**1.5*np.trace(G1@G2)-2*t**6/d**2.5*np.trace(G1@G1@G1)
def occupied(x,t):
 L=orbital(x);G=L@L.T
 # H = [Delta I, 2t L; 2t L^T,-Delta I]; negative graph over bottom.
 e,W=eigh(np.eye(4)+4*t*t*L.T@L)
 K=-2*t*L@W@np.diag(1/(1+np.sqrt(e)))@W.T
 e,W=eigh(np.eye(4)+K.T@K)
 F=np.vstack([K,np.eye(4)])@W@np.diag(e**-.5)@W.T
 H=np.block([[np.eye(4),2*t*L],[2*t*L.T,-np.eye(4)]])
 assert np.linalg.norm(H@F-F@(F.T@H@F))<1e-11
 return F
def berry_rect(n,dim,smax,w1,w2):
 a=np.diag(np.sqrt(np.arange(1,dim)),1);q=(a+a.T)/np.sqrt(2);p=(a-a.T)/(1j*np.sqrt(2))
 def state(s,w):
  H=((p-s*q)@(p-s*q)+w*w*q@q)/2
  val,vec=eigh(H);return vec[:,n]
 pts=[]
 for a,b in [((0,w1),(smax,w1)),((smax,w1),(smax,w2)),((smax,w2),(0,w2)),((0,w2),(0,w1))]:
  pts.extend([np.array(a)*(1-u)+np.array(b)*u for u in np.arange(100)/100])
 states=[state(*v) for v in pts]
 product=np.prod([np.vdot(x,y)/abs(np.vdot(x,y)) for x,y in zip(states,states[1:]+states[:1])])
 # Berry phase minus phase of Bargmann product
 return -np.angle(product),-(n+.5)*smax/2*(1/w1-1/w2)
from scipy import sparse as sp
from scipy.sparse.linalg import expm_multiply
def transport_cell(lam):
 t=.6;w=np.sqrt(t**4/(1+4*t*t)**1.5*kval)[[0,3]];d=3
 a=np.diag(np.sqrt(np.arange(1,d)),1);ops=[np.kron(a,np.eye(d)),np.kron(np.eye(d),a)]
 qs=[(op+op.T)/np.sqrt(2*wi) for op,wi in zip(ops,w)]
 basis=np.eye(5)[[0,3]]
 def pol(a,b,c):return (cubic(a+b+c,t)-cubic(a+b,t)-cubic(a+c,t)-cubic(b+c,t)+cubic(a,t)+cubic(b,t)+cubic(c,t))/6
 V=np.zeros((d*d,d*d))
 for i,j,k in itertools.combinations_with_replacement(range(2),3):
  mul=1 if i==k else 3 if i==j or j==k else 6
  V+=mul*pol(basis[i],basis[j],basis[k])*(qs[i]@qs[j]@qs[k])
 labels=np.array(list(itertools.product(range(d),repeat=2)));E=labels@w;ix=np.argsort(E);E=E[ix];labels=labels[ix];V=V[np.ix_(ix,ix)]
 H=np.diag(E)+lam*V;ev,U=eigh(H)
 gap=min(np.diff(E)); bound=lam*np.linalg.norm(V,2)
 assert 2*bound<gap
 return w,labels,E,ev,[U.T@a[np.ix_(ix,ix)]@U for a in ops],bound
def transport(scale,lam,g,err):
 w,labels,E,ev,ops,bound=transport_cell(lam)
 links=np.array(list(itertools.product([-1,0,1],repeat=2)));ix={tuple(x):i for i,x in enumerate(links)}
 r=[]
 for a,b,e in itertools.product(range(9),range(9),range(9)):r.append(np.r_[labels[a]-links[e],labels[b]+links[e]])
 r=np.array(r)
 E0=(E[:,None,None]+scale*E[None,:,None]+(scale-1)*(links@w)[None,None,:]).ravel()
 diag=(ev[:,None,None]+scale*ev[None,:,None]+(scale-1)*(links@w)[None,None,:]).ravel()
 G0=np.array([0,0,1,0]); mask=np.all(r==G0,axis=1);i0=(np.where(np.all(labels==[0,0],axis=1))[0][0]*81+np.where(np.all(labels==[1,0],axis=1))[0][0]*9+ix[0,0]);it=(np.where(np.all(labels==[1,0],axis=1))[0][0]*81+np.where(np.all(labels==[0,0],axis=1))[0][0]*9+ix[1,0])
 assert mask[i0] and mask[it]
 gap=float(min(abs(E0[~mask]-E0[i0])))
 H=sp.diags(diag,dtype=complex); hop=sp.csr_matrix(H.shape,dtype=complex)
 for k,op in enumerate(ops):
  for l,weight in [(k,1),(1-k,err)]:
   S=np.zeros((9,9))
   for j,e in enumerate(links):
    t=e.copy();t[l]+=1
    if tuple(t) in ix:S[ix[tuple(t)],j]=1
   X=sp.kron(sp.kron(sp.csr_matrix(op.T),sp.csr_matrix(op)),sp.csr_matrix(S),format='csr')
   hop+=weight*(X+X.T)
 H-=g*hop
 # Compute exact norm bound by Frobenius conservative or row sum.
 hn=float(abs(hop).sum(axis=0).max())*g;total=(1+scale)*bound+hn
 v=np.zeros(len(diag),complex);v[i0]=1
 ee,UU=eigh(H.toarray()); states=(UU@(np.exp(-1j*ee[:,None]*np.linspace(0,np.pi/(2*g),51)[None,:])*(UU.conj().T@v)[:,None])).T
 prob=abs(states)**2;leak=prob[:,~mask].sum(axis=1);target=prob[:,it]
 # charge hypercharge combined syndrome vs stricter branch-wise
 charges=np.array([-2,3]);qmask=(r.reshape(-1,2,2)@charges==G0.reshape(2,2)@charges).all(axis=1)
 return {'scale':scale,'lambda':lam,'g':g,'wrong_link_amplitude':err,'dimension':len(diag),'target_shell_dimension':int(mask.sum()),'unperturbed_other_sector_gap':gap,'perturbation_bound':total,'spectral_gap_certified':bool(2*total<gap),'all_time_leakage_bound':min(1.,(4*total/(gap-2*total))**2) if 2*total<gap else None,'max_branch_Gauss_leakage':float(max(leak)),'max_U1_leakage':float(max(prob[:,~qmask].sum(axis=1))),'final_target_probability':float(target[-1]),'max_target_probability':float(max(target)),'norm_error':float(max(abs(prob.sum(axis=1)-1)))}
def triangle_clock():
 X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z0=np.diag([1,-1]); I=np.eye(2)
 def op(a,k):return np.kron(np.kron(a if k==0 else I,a if k==1 else I),a if k==2 else I)
 S=np.zeros((8,8))
 for i in range(8):
  b=[(i>>k)&1 for k in [2,1,0]];z=[b[2],b[0],b[1]];S[4*z[0]+2*z[1]+z[2],i]=1
 H=sum(op(a,i)@op(a,j)/4 for i,j in [(0,1),(1,2),(2,0)] for a in [X,Y,Z0]);assert np.max(abs(H@S-S@H))<1e-12
 w,U=eigh(H);assert np.allclose(w,[-.75]*4+[.75]*4)
 # fixed Mz +1/2 clock ground eigenspace with S eigenvalues e±2pi i/3
 sub=[1,2,4];p,V=np.linalg.eig(S[np.ix_(sub,sub)])
 result=[]
 for phase in p:
  if abs(phase-1)<1e-8:continue
  # Four matter sites, four synchronized local clock phase sectors.
  Hm=np.zeros((4,4),complex)
  for i in range(4):j=(i+1)%4;Hm[j,i]=-phase;Hm[i,j]=-phase.conjugate()
  eig=eigh(Hm,eigvals_only=True);psi=expm(-1j*.5*Hm)[:,0]
  result.append({'clock_eigenphase':float(np.angle(phase)),'loop_wilson_phase':float(np.angle(phase**4)),'matter_spectrum':eig.tolist(),'clock_ground_energy':-.75,'probabilities_time_half':(abs(psi)**2).tolist()})
 # compare all possible local orientation assignments on ring; matter chooses zero flux for a single particle.
 sectors=[]
 for signs in itertools.product([-1,1],repeat=4):
  phase=np.exp(2j*np.pi*np.array(signs)/3);Hm=np.zeros((4,4),complex)
  for i in range(4):j=(i+1)%4;Hm[j,i]=-phase[i];Hm[i,j]=-phase[i].conjugate()
  sectors.append({'signs':signs,'flux':float(np.angle(np.prod(phase))),'matter_ground':float(eigh(Hm,eigvals_only=True)[0])})
 return {'clock_energy':w.tolist(),'orientation_data':result,'orientation_ground_energies':sectors}
def main():
 out=[]
 for scale in [1,np.sqrt(101),3.14159]:
  for g in [.003,.01,.03]:
   out.append(transport(scale,.01,g,.35))
 out.append(transport(np.sqrt(101),.0001,.00005,.35))
 print(json.dumps({'transport':out,'triangle_clock':triangle_clock()},indent=2))
if __name__=='__main__':main()
