"""Affine always-ready channel: exact conditional escape from pure product bound."""
from fractions import Fraction as F
import numpy as np, json, itertools
from pathlib import Path
from heterogeneous import direct
from product_beta import build

def test(n,ks,js,x,y,A,B):
 Q=np.array([[1.]]);g=np.array([1.]);E=np.array([0.]);O=np.array([1.]);V=np.array([1.])
 for k,j in zip(ks,js):
  H,Z,_=build(n,k);w,W=np.linalg.eigh(H);Q=np.kron(Q,W);g=np.kron(g,np.ones(len(H))/np.sqrt(len(H)))
  E=(E[:,None]+j*w[None,:]).ravel();O=np.kron(O,Z[:,x]);V=np.kron(V,Z[:,y])
 E[0]=np.inf;P=np.prod([k/n for k in ks])
 def R(v):return Q@((Q.T@v)/E)
 def coeff(o,v,p):
  oc=o-p;vc=v-p;w=R(vc*g)
  return np.array([-2*(oc*g)@w, w@(oc*w)+2*(oc*g)@R(vc*w)])/p
 old=coeff(O,V,P);new=coeff(A+B*O,A+B*V,A+B*P)
 s=B*P/(A+B*P);pred=old*np.array([s*B,s*B*B]);assert np.max(np.abs(new-pred))<1e-9
 return dict(n=n,ks=ks,rates=js,x=x,y=y,old=old.tolist(),new=new.tolist(),predicted=pred.tolist())
def main():
 A=F(1,5);B=F(4,5);P=F(1,4);s=B*P/(A+B*P);b0=F(3,4);b1=F(1,2)+(b0-F(1,2))/s
 assert b1==1 and A+B*P==F(2,5)
 rows=[test(n,ks,js,x,y,float(A),float(B)) for n,ks in [(4,(2,2)),(4,(1,3)),(4,(1,2,3)),(6,(3,3))] for js in [(1,1,1)[:len(ks)],(.7,1.3,2)[:len(ks)]] for x,y in [(0,0),(0,1),(0,n//2)]]
 cases=[]
 for r in range(2,17):
  p=F(1,2);P=p**r;b0=1-F(1,2*r);s=2*b0-1
  ratio=P*(1-s)/s;B=1/(1+ratio);A=ratio*B
  assert B*P/(A+B*P)==s and F(1,2)+(b0-F(1,2))/s==1
  cases.append(dict(r=r,A=str(A),B=str(B),base_readiness=str(A+B*P)))
 out=dict(two_layer=dict(A='1/5',B='4/5',readiness='2/5',conditional_beta='1',linear_response_fraction='2/5'),finite_exact_affine_rescaling=rows,additional_tuned_depths=cases,scope='Supplied affine bypass of joint readiness, static fixed-source conditional metric only; not GR or autonomous selection.')
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
 print('PASS affine clock escape',len(rows))
if __name__=='__main__': main()
