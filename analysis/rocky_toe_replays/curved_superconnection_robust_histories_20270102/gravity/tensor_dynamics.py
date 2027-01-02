"""Finite staggered Regge tensor Hamiltonian after local optical constraint.
Exact polynomial kinetic-closure check, and native two-mode spectra.
"""
from pathlib import Path
import json,itertools as it
import numpy as np
from scipy.linalg import null_space,eigvalsh
from regge_symbol import *
def evalp(A,k):
    return np.array([[sum(float(v)*np.exp(.5j*np.dot(d,k)) for d,v in x.items())for x in row]for row in A])
pairs=list(it.combinations(range(3),2))
hb=[]
for j in range(6):
 h=np.zeros(6);h[j]=1
 hb.append(np.array([[h[0],h[3],h[4]],[h[3],h[1],h[5]],[h[4],h[5],h[2]]]))
def vec(h):return np.r_[np.diag(h),*[h[i,j]for i,j in pairs]]
def dual(p):return sum((p[j]*hb[j]/(1 if j<3 else 2)for j in range(6)),np.zeros((3,3)))
def polynomial_kinetic(g):
 W,Ws,C,L=transforms();FP=expectedFP(W,Ws);Z=[w-ws for w,ws in zip(W,Ws)]
 b=mat(g.tolist())
 for i,j in pairs:b[i][j]=b[j][i]=(W[i]*W[j]+Ws[i]*Ws[j])*(g[i,j]/2)
 bv=[b[i][i]for i in range(3)]+[b[i][j]for i,j in pairs]
 S=scale(mul([bv],FP),2)[0]
 # canonical scalar conjugate momentum matrix pi; H factor normalized by sqrt det g
 pi=mat(s.zeros(3).tolist())
 for i in range(3):pi[i][i]=S[i]
 for j,(i,k) in enumerate(pairs,3):pi[i][k]=pi[k][i]=S[j]*s.Rational(1,2)
 bp=mul(b,pi);tr=sum((bp[i][i]for i in range(3)),P())
 NS=ssub(mul(bp,b),scale(b,tr*s.Rational(1,2)))
 det=P()
 for perm in it.permutations(range(3)):
  inversions=sum(perm[i]>perm[j]for i,j in pairs)
  v=p((-1)**inversions)
  for i in range(3):v=v*b[i][perm[i]]
  det+=v
 assert count(simp(ssub(NS,scale(outer(Z,Z),det*s.Rational(1,2)))))==0
 # actual inverse-DeWitt kinetic, polynomial in b with range finite by phase parity
 columns=[]
 for idx in range(6):
  pi=mat((s.Matrix(hb[idx].astype(int).tolist())/(1 if idx<3 else 2)).tolist())
  bp=mul(b,pi);tr=sum((bp[i][i]for i in range(3)),P())
  N=ssub(mul(bp,b),scale(b,tr*s.Rational(1,2)))
  columns.append([N[i][i]for i in range(3)]+[N[i][j]for i,j in pairs])
 N=simp([list(row)for row in transpose(columns)])
 # h components live at site (diagonal) or face midpoint (offdiag)
 offsets=[zero]*3+[D[j]for j in range(3,6)]
 max_range=0;raw=0
 for i in range(6):
  for j in range(6):
   for d,v in N[i][j].items():
    # centered Fourier p_j has offset_j, output h_i offset_i; shift raw = (d+offset_i-offset_j)/2.
    r=[d[k]+offsets[i][k]-offsets[j][k]for k in range(3)]
    assert all(x%2==0 for x in r)
    max_range=max(max_range,sum(abs(x)//2 for x in r));raw+=1
 return b,FP,S,N,dict(exact_kinetic_closure=True,inverse_kinetic_coefficients=raw,max_raw_manhattan_range=max_range)
def checks(g):
 b,FP,S,N,base=polynomial_kinetic(g)
 g=np.array(g,float);detg=np.linalg.det(g)
 vals=[];defect=0;max_disp=0;min_kin=1e9;min_b=1e9;max_aniso=0;norm=0
 for n in (3,4,5,6,8):
  for p0 in it.product(range(n),repeat=3):
   if p0==(0,0,0):continue
   k=np.array(p0)*2*np.pi/n;k=(k+np.pi)%(2*np.pi)-np.pi
   sh=2*np.sin(k/2);B=evalp(b,k).real;iv=np.linalg.inv(B)
   min_b=min(min_b,float(np.linalg.eigvalsh(B)[0]))
   assert np.linalg.eigvalsh(B)[0]>0
   srow=evalp([S],k)[0]
   H=evalp(FP,k)/np.sqrt(detg);NN=evalp(N,k)/np.sqrt(detg)
   G=np.array([vec(np.outer(sh,e)+np.outer(e,sh))for e in np.eye(3)]).T
   x=NN@srow.conj();err=np.linalg.norm(x-G@np.linalg.lstsq(G,x,rcond=None)[0]);defect=max(defect,float(err))
   # b-transverse, b-traceless configurations
   k_up=iv@sh
   B0=null_space(np.vstack([np.column_stack([h@k_up for h in hb]),np.array([np.trace(iv@h)for h in hb])]))
   assert B0.shape[1]==2
   # TT kinetic P_B mass and curvature generalized eigenproblem
   P=np.array([[np.trace(iv@a@iv@c)for c in hb]for a in hb])
   K=-B0.conj().T@H@B0;Mtt=np.sqrt(detg)*(B0.conj().T@P@B0)
   Mmin=np.linalg.eigvalsh(Mtt)[0];min_kin=min(min_kin,float(Mmin));assert Mmin>0
   omega=eigvalsh(K,Mtt)
   expected=np.linalg.det(B)*(sh@iv@sh)/(4*detg)
   max_disp=max(max_disp,float(np.max(abs(omega-expected))))
   vals.append(expected);assert expected>0
   # canonical time update on TT h
   norm=max(norm,float(np.linalg.norm(-NN@H@B0-B0*expected)))
   # compare same g Maxwell Hodge small direction (after one global normalizing factor four)
   max_aniso=max(max_aniso,float(abs(4*expected/(sh@np.linalg.inv(g)@sh)-1)))
 assert defect<1e-10 and max_disp<1e-10 and norm<1e-10
 long=[]
 for d in ([1,0,0],[1,1,0],[1,1,1],[1,2,3],[1,-1,1]):
  for n in [16,64,256,1024]:
   k=np.array(d)*2*np.pi/n;sh=2*np.sin(k/2);B=evalp(b,k).real;val=np.linalg.det(B)*sh@np.linalg.inv(B)@sh/detg
   long.append(dict(direction=d,size=n,normalized_speed_ratio=float(val/(sh@np.linalg.inv(g)@sh))))
 return dict(**base,momenta=len(vals),minimum_effective_metric=min_b,minimum_physical_mass=min_kin,minimum_omega_squared=min(vals),maximum_omega_squared=max(vals),maximum_scalar_bracket_defect=defect,maximum_polarization_dispersion_residual=max_disp,maximum_full_TT_update_residual=norm,maximum_finite_wavelength_cone_difference=max_aniso,long_wave=long)
def weights(g):
 # real-space endpoint lapse weights in the optical-free body variation
 g=np.array(g,float);tr=np.trace(g);off=np.sum(np.triu(g,1))
 weights={}
 for d in it.product((0,1),repeat=3):
  if sum(d) in (0,3):w=tr+off
  else:
   if sum(d)==2:dsmall=tuple(1-x for x in d)
   else:dsmall=d
   j,k=[i for i,x in enumerate(dsmall)if x==0];w=g[j,k]
  weights[''.join(map(str,d))]=float(w)
 return dict(weights=weights,sum_weights=sum(weights.values()),uniform_expected=2*np.sum(g),minimum_weight=min(weights.values()))
def main():
 g0=s.eye(3);g1=s.eye(3)-s.ones(3)/4
 rows=[]
 for name,g in [('Euclidean',g0),('native',g1),('sheared',s.Matrix([[2,s.Rational(1,5),s.Rational(1,10)],[s.Rational(1,5),1,s.Rational(3,10)],[s.Rational(1,10),s.Rational(3,10),s.Rational(7,5)]]))]:
  r=checks(g);r['optical_free_lapse_weights']=weights(g);r['name']=name;rows.append(r);print(name,{k:v for k,v in r.items()if k!='long_wave'},flush=True)
 Path(__file__).with_suffix('.json').write_text(json.dumps(dict(cases=rows),indent=2)+'\n')
if __name__=='__main__':main()
