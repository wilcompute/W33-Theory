"""Native tetrahedral spin-3/2 shear quadrupoles: deterministic recovery, dense gate holonomy and intrinsic five-loop orientation."""
from itertools import combinations,permutations
from pathlib import Path
import json
import sympy as s
import numpy as np
P=Path(__file__).parent
I=s.I; R=s.Rational; rt=s.sqrt
j=R(3,2); m=[j-k for k in range(4)]
Jp=s.zeros(4)
for i in range(1,4): Jp[i-1,i]=rt(j*(j+1)-m[i]*(m[i]+1))
J=[(Jp+Jp.T)/2,(Jp-Jp.T)/(2*I),s.diag(*m)]
E=[s.diag(1,-1,0)/rt(2),s.diag(1,1,-2)/rt(6),s.Matrix([[0,1,0],[1,0,0],[0,0,0]])/rt(2),s.Matrix([[0,0,1],[0,0,0],[1,0,0]])/rt(2),s.Matrix([[0,0,0],[0,0,1],[0,1,0]])/rt(2)]
def sm(M):return M.applyfunc(s.simplify)
Id=s.eye(4)
G=[sm(rt(R(2,3))*sum((e[k,l]*(J[k]*J[l]+J[l]*J[k])/2 for k in range(3) for l in range(3)),s.zeros(4))) for e in E]
assert all(sm(a*b+b*a)==2*int(i==k)*Id for i,a in enumerate(G) for k,b in enumerate(G))
vol=s.prod([]) # use matrix multiplication explicitly
vol=G[0]*G[1]*G[2]*G[3]*G[4]; chir=s.simplify(s.trace(vol)/4); assert sm(vol)==chir*Id and chir in (-1,1)
V=list(map(s.Matrix,[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]))
edges=list(combinations(range(4),2)); dirs=[(V[b]-V[a])/rt(8) for a,b in edges]
S=[rt(R(3,2))*(u*u.T-s.eye(3)/3) for u in dirs]
N=[sm(s.Matrix([s.trace(e*x) for e in E])) for x in S]
Gram=sm(s.Matrix(6,6,lambda a,b:(N[a].T*N[b])[0]))
assert Gram.eigenvals()=={0:1,R(3,4):2,R(3,2):3}
# In this spin representation Q(n) is J_u^2-5/4, and + is |m|=3/2.
Q=[sm(sum((x*g for x,g in zip(n,G)),s.zeros(4))) for n in N]
for u,q in zip(dirs,Q):
 ju=sum((x*k for x,k in zip(u,J)),s.zeros(4))
 assert sm(q-ju**2+R(5,4)*Id)==s.zeros(4)
proj=lambda q,sign=1:(Id+sign*q)/2
Pj=[proj(q) for q in Q]
# All matrix comparisons use complex double precision; exact scalar certificates derive from Gram/determinant identities.
arr=lambda t:np.array(t.tolist(),dtype=complex)
qq=list(map(arr,Q)); ppj=list(map(arr,Pj)); eye=np.eye(4)
counts=0; maxres=0.
for a,b in permutations(range(6),2):
 c=float(Gram[a,b]); pp=(1+c)/2; pm=(1-c)/2
 t=(qq[a]-c*qq[b])/np.sqrt(1-c*c)
 good=ppj[b]@ppj[a]/np.sqrt(pp); bad=t@(eye-ppj[b])@ppj[a]/np.sqrt(pm)
 maxres=max(maxres,np.linalg.norm(t@t-eye),np.linalg.norm(t@qq[b]+qq[b]@t),np.linalg.norm(good-bad),np.linalg.norm(good.conj().T@good-ppj[a]))
 counts+=1
def loop(Pj,Gm,seq):
 w=Pj[seq[0]]; p=s.Integer(1)
 for a,b in zip(seq,seq[1:]+seq[:1]):
  w=Pj[b]@w; p*=(1+Gm[a,b])/2
 return w/float(rt(p)),s.simplify(p)
W1,p1=loop(ppj,Gram,[0,1,2]); W2,p2=loop(ppj,Gram,[0,1,3])
def triangle(seq):
 a,b,c=[Gram[i,j] for i,j in zip(seq,seq[1:]+seq[:1])]
 return s.simplify((1+a+b+c)/rt(2*(1+a)*(1+b)*(1+c)))
tr1=triangle([0,1,2]); assert tr1==10*rt(7)/49
assert not s.simplify(4*tr1**2).is_integer
assert triangle([0,1,3])==tr1
D1=s.prod(1+Gram[a,b] for a,b in [(0,1),(1,2),(2,0)])
D2=s.prod(1+Gram[a,b] for a,b in [(0,1),(1,3),(3,0)])
half=s.simplify(1-Gram.extract([0,1,2,3],[0,1,2,3]).det()*(1-Gram[0,1]**2)/(2*D1*D2)); assert half!=1
comm=W1@W2@W1.conj().T@W2.conj().T
maxres=max(maxres,abs(np.trace(W1)/2-float(tr1)),abs(np.trace(W2)/2-float(tr1)),abs(np.trace(comm)/2-float(half)))
ref=[n.copy() for n in N]
for n in ref:n[0]=-n[0]
Qr=[sum((x*g for x,g in zip(n,G)),s.zeros(4)) for n in ref]
Pr=[arr(proj(q)) for q in Qr]
def even_trace(seq):
 # normalized trace of 0,2,4 Clifford factors from pairings.
 out=s.Integer(1)
 for i,j in combinations(range(5),2):out+=Gram[seq[i],seq[j]]
 for i,j,k,l in combinations(range(5),4):
  a,b,c,d=[seq[x]for x in [i,j,k,l]]
  out+=Gram[a,b]*Gram[c,d]-Gram[a,c]*Gram[b,d]+Gram[a,d]*Gram[b,c]
 return out
rows=[]
for seq in ([0,1,2,3,4],[0,1,2,4,3],[0,2,4,1,3]):
 w,p=loop(ppj,Gram,list(seq)); wr,pr=loop(Pr,Gram,list(seq))
 d=s.simplify(s.Matrix.hstack(*[N[a] for a in seq]).det())
 e=even_trace([seq[0]]+list(reversed(seq[1:])))
 t=s.simplify((e+chir*d)/(16*rt(p))); tr=s.simplify((e-chir*d)/(16*rt(p)))
 maxres=max(maxres,abs(np.trace(w)/2-float(t)),abs(np.trace(wr)/2-float(tr)))
 rows.append(dict(cycle=list(seq),success=str(p),oriented_det=str(d),half_trace=str(t),reflected_half_trace=str(tr),difference=str(s.simplify(t-tr)),unconditional_interference_difference=str(s.simplify((t-tr)*rt(p)))))
assert maxres<1e-12
# Uniform native triangle/inverse walk with a fixed base: exact rational first-moment spectrum.
_,u=np.linalg.eigh(ppj[0]); B=u[:,-2:]
Pa=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]],complex),np.diag([1.,-1.])]
RR=[]
for a,b in permutations(range(1,6),2):
 W,p=loop(ppj,Gram,[0,a,b]); U=B.conj().T@W@B
 RR.append(np.array([[np.trace(x@U@y@U.conj().T).real/2 for y in Pa]for x in Pa]))
C=np.mean(RR,axis=0); ev=np.linalg.eigvalsh(C); cp=np.poly(C)
from functools import lru_cache
@lru_cache(None)
def trace_cliff(word):
 if not word:return s.Integer(1)
 if len(word)==5:
  if len(set(word))<5:return s.Integer(0)
  return s.simplify(chir*s.Matrix.hstack(*[N[i] for i in word]).det())
 if len(word)%2:return s.Integer(0)
 return s.simplify(sum((-1)**(k+1)*Gram[word[0],word[k]]*trace_cliff(word[1:k]+word[k+1:]) for k in range(1,len(word))))
@lru_cache(None)
def trace_projs(word):
 return sum(trace_cliff(w) for k in range(len(word)+1) for w in combinations(word,k))/2**(len(word)-1)
loops=list(permutations(range(1,6),2))
ps=[s.prod((1+Gram[i,j])/2 for i,j in [(0,a),(a,b),(b,0)])for a,b in loops]
al=[trace_projs((0,b,a)) for a,b in loops]
BG=s.Matrix(20,20,lambda i,j: al[i]*al[j]-trace_projs((0,loops[i][1],loops[i][0],0,loops[j][1],loops[j][0])))
assert BG==BG.T
# BG_ij = b_i dot b_j for unnormalized quaternion imaginary parts.
# Its weighted Gram has exactly the nonzero eigenvalues of M.
Mgram=BG*s.diag(*[1/(20*p) for p in ps]); t1=s.trace(Mgram); t2=s.trace(Mgram**2); t3=s.trace(Mgram**3)
z=s.symbols('z'); detM=(t1**3-3*t1*t2+2*t3)/6
Mpoly=z**3-t1*z**2+(t1*t1-t2)*z/2-detM
base=sum(2*a*a/p-1 for a,p in zip(al,ps))/20
poly=s.factor(8*Mpoly.subs(z,(z-base)/2))
cp_exact=[float(x)for x in s.Poly(poly,z).all_coeffs()]
assert np.max(np.abs(cp-np.array(cp_exact)))<1e-12
evtrace=-s.Poly(poly,z).all_coeffs()[1]
walk=dict(triangles=len(RR),charpoly_exact=str(poly),first_moment_eigenvalues=[round(float(x),12)for x in ev],trace_exact=str(evtrace),absolute_gap=round(float(1-max(abs(ev))),12))
# Physical rotations act on shear tensor with det +1 even under 3D reflections.
for r in [s.diag(-1,1,1),s.diag(-1,-1,-1),s.Matrix([[0,-1,0],[1,0,0],[0,0,1]])]:
 T=s.Matrix(5,5,lambda a,b:s.simplify(s.trace(E[a]*r*E[b]*r.T)))
 assert T.det()==1 and sm(T.T*T)==s.eye(5)
# Heavy-light axial connection at north (P sign of Jz^2-5/4).
# Curvature for directions at north rotation Rx,Ry: P [dP_x,dP_y] P.
Qz=J[2]**2-R(5,4)*Id
res={}
for sign in (1,-1):
 p=proj(Qz,sign)
 ids=[k for k in range(4) if p[k,k]==1]
 jj=[sm((p*x*p).extract(ids,ids)) for x in J]
 dpx=-I*(J[0]*p-p*J[0]); dpy=-I*(J[1]*p-p*J[1])
 F=sm((p*(dpx*dpy-dpy*dpx)*p).extract(ids,ids))
 # target curvature magnitude equal 3/2 in both, opposite orientation, off-diagonal controls vanish only heavy.
 Fval=[str(v)for v in F.eigenvals().keys()]
 # Director loop R_y(pi) leaves Qz unchanged swaps m labels.
 # numerical path of exact polar steps gives analytic exp(i pi P Jy P) followed by rotation.
 js=np.array(J[1]).astype(complex); j2=np.array(jj[1]).astype(complex)
 from scipy.linalg import expm
 py=np.array(p).astype(complex)
 U=expm(-1j*np.pi*js)
 analytic=U[np.ix_(ids,ids)]@expm(1j*np.pi*j2)
 step_results=[]
 for no in (16,64,256):
  w=py.copy(); prev=py; suc=1.
  for k in range(1,no+1):
   rot=expm(-1j*np.pi*k/no*js); pn=rot@py@rot.conj().T
   prob=(np.trace(pn@prev)/2).real; suc*=prob; w=pn@w/np.sqrt(prob);prev=pn
  step_results.append([no,round(suc,12),round(float(np.linalg.norm(w[np.ix_(ids,ids)]-analytic)),12)])
 res['heavy' if sign==1 else 'light']={'projected_J':[str(v)for v in jj],'curvature_eigenvalues':Fval,'director_pi_loop':[[[round(v.real,10),round(v.imag,10)] for v in row] for row in analytic],'subdivision':step_results}
out=dict(edges=edges,gram=[[str(g) for g in row]for row in Gram.tolist()],gram_spectrum={str(v):m for v,m in Gram.eigenvals().items()},chirality=str(chir),deterministic_recovery_checks=counts,maximum_matrix_residual=float(f"{maxres:.3e}"),triangle_halftrace=str(tr1),triangle_probability=str(p1),commutator_halftrace=str(half),five_loops=rows,triangle_walk=walk,physical_reflection_determinant=1,axial_connection=res)
(P/'holonomy.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
