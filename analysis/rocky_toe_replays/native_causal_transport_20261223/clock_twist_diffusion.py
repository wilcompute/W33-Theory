"""Exact small-twist curvature of native fixed-residue clock Laplacians."""
from selector_functions import *
import sympy as sp
import math
def run(mask):
 L,G,live=states(mask);g=G[live][:,live];nc,lab=connected_components(g,directed=True,connection='strong')
 rows=[]
 for c in range(nc):
  ids=live[lab==c];F=G[ids][:,ids].toarray().astype(np.int64);n=len(ids);A=F+F.T
  deg=A.sum(axis=1);Lap=np.diag(deg)-A
  b=F.sum(axis=0)-F.sum(axis=1)
  # Fix potential at vertex 0. b has sum zero. Exact solve in rational arithmetic.
  x=sp.Matrix(Lap[1:,1:].tolist()).inv()*sp.Matrix(b[1:].tolist());phi=[sp.Integer(0)]+list(x)
  corr=sum(sp.Integer(int(b[i]))*phi[i] for i in range(n))
  # all directed forward edges count once. Laplacian quotient.
  E=sp.Integer(int(F.sum()));D=sp.factor((E-corr)/n);assert D>0
  D2=sum((1+phi[i]-phi[j])**2 for i,j in zip(*F.nonzero()))/n;assert D2==D
  sample=[]
  for q in [.001,.01,.05,2*np.pi/63]:
   H=np.diag(deg)-np.exp(1j*q)*F-np.exp(-1j*q)*F.T
   mine=float(np.linalg.eigvalsh(H)[0]);sample.append({'q':float(q),'lambda_min':mine,'ratio_to_Dq2':mine/(float(D)*q*q)})
  rows.append({'SCC':c,'pointer_count':n,'forward_edges':int(E),'diffusion_curvature_exact':str(D),'D':float(D),'sample':sample})
 return {'mask':mask,'rows':rows}
# Universal cover-clock trial bound at identity data and fixed residue sector.
# V=7k², E=21k²; at most floor(V/2) eligible forward edges.
rows=[]
for k in [1,2,3,4,8,12,24,48]:
 V=7*k*k;E=3*V
 rows.append({'cover_k':k,'vertices':V,'edges':E,'count_modulus':3*E,'gap_upper_J':4*(V//2)*math.sin(math.pi/(3*E))**2,'V_times_gap_upper':V*4*(V//2)*math.sin(math.pi/(3*E))**2})
print(json.dumps({'finite_twists':[run(7),run(11)],'fixed_residue_cover_gap_upper':rows},indent=2))
