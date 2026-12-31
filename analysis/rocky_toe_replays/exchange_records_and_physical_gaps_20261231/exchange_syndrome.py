"""Strengthens exchange.py locality obstruction to arbitrary syndrome-only matrices."""
from exchange import affine,basis,lossops,mx
import itertools as it,json,numpy as np
from fractions import Fraction
def main():
 s6,i6,b6,K6=basis(6);s5,i5,b5,K5=basis(5)
 C=affine();P=np.zeros((len(s6),16),dtype=np.int64)
 for a,b in it.product(C,C):P[i6[a+tuple(i+9 for i in b)]]=np.kron(C[a],C[b])
 Rr=np.zeros_like(P);Ri=np.zeros_like(P)
 for j in np.where(np.any(P,axis=1))[0]:
  s=s6[j]
  for mask in range(64):
   vs=[(i+9)%18 if (mask>>k)&1 else i for k,i in enumerate(s)]
   if len(set(vs))!=6:continue
   sg=(-1)**sum(a>b for a,b in it.combinations(vs,2));i=i6[tuple(sorted(vs))]
   k=mask.bit_count()%4
   (Rr if k%2==0 else Ri)[i]+=sg*(1 if k<2 else -1)*P[j]
 L=lossops(s6,i5)
 # Use Gaussian integers exactly (complex128 represents all bounded integer products here exactly).
 Y=np.hstack([l@(Rr+1j*Ri) for l in L])
 assert np.all(Y.real==Y.real.astype(np.int64)) and np.all(Y.imag==Y.imag.astype(np.int64))
 assert mx(Y.conj().T@Y-192*np.eye(288))==0
 A=Y[:,:144];B=Y[:,144:];common=np.where(np.any(A,axis=1)&np.any(B,axis=1))[0]
 masks=np.array([sum(1<<k for k in s) for s in s5]);active=np.where(np.any(Y,axis=1))[0]
 w={};examples={}
 for r in common:
  neigh=[j for j in active if int(masks[j]^masks[r]).bit_count()<=4]
  z=Y[neigh,:]
  for c in np.where((A[r]!=0)&(B[r]!=0))[0]:
   if np.all(z[:,c]*Y[r,c+144]==z[:,c+144]*Y[r,c]):
    a=int(abs(Y[r,c])**2);b=int(abs(Y[r,c+144])**2)
    assert np.count_nonzero(Y[r,c%16::16])==2
    ratio=Y[r,c+144]/Y[r,c];assert ratio in (1j,-1j)
    key=(int(c//16),int(b5[r]),int(ratio.imag))
    w.setdefault(key,[0,Fraction(0)]);w[key][0]+=1;w[key][1]+=Fraction(a*b,a+b)
    if c==97 and b5[r] not in examples:
     ai=Y[r,c];bi=Y[r,c+144]
     examples[int(b5[r])]=dict(row=int(r),determinant=list(s5[r]),active_neighbors=len(neigh),column_A=97,column_B=241,A=[int(ai.real),int(ai.imag)],B=[int(bi.real),int(bi.imag)])
 assert len(w)==72
 sq=Fraction(0);count=0
 for i,sign in it.product(range(9),(-1,1)):
  weights=[w[i,b,sign][1] for b in (1,2,3,4)]
  counts=[w[i,b,sign][0] for b in (1,2,3,4)]
  assert counts==[24,72,72,24] and weights==[48,144,144,48]
  ds=[-5,-1,1,5];mean=sum(a*b for a,b in zip(weights,ds))/sum(weights)
  sq+=sum(a*(b-mean)**2 for a,b in zip(weights,ds));count+=sum(counts)
 lower=sq*3/(24**2*288)
 assert count==3456 and lower==Fraction(7,8)
 print(json.dumps(dict(witnesses=count,flavor_ratio_bins=len(w),each_flavor_sign_counts=[24,72,72,24],each_flavor_sign_integer_weights=[48,144,144,48],all_rows_only_matching_pair=True,ratios=['-i','+i'],minimum_mean_squared_generator_mismatch=str(lower)),indent=2))
if __name__=='__main__':main()
