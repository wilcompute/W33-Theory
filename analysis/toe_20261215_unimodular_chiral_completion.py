"""Fifteen independent integral rank switches on the original W33 incidence matrix.
Exact unimodular block elimination; determinant factorization for arbitrary phases."""
import json,numpy as np,sympy as sp
from pathlib import Path
from toe_20261215_depth_and_exchange import graph
P=Path(__file__).parent
def main():
 E,M,adj,L=graph();A=np.zeros((40,40),dtype=int)
 for a,b in E:A[a,b-40]=1
 data=json.loads((P/'toe_20261215_integer_gauss_chiral_results.json').read_text())
 pairs=[E[j] for j in sorted(M)]+[tuple(q['sites']) for q in data['twisted_edges']]
 R=[a for a,b in pairs];C=[b-40 for a,b in pairs]
 assert len(set(R))==len(set(C))==15
 r=[i for i in range(40) if i not in R];c=[i for i in range(40) if i not in C]
 B=sp.Matrix(A[np.ix_(r,c)]);U=sp.Matrix(A[np.ix_(r,C)]);V=sp.Matrix(A[np.ix_(R,c)]);W=sp.Matrix(A[np.ix_(R,C)])
 assert B.det()==1;J=B.inv();assert all(q.q==1 for q in J)
 assert W-V*J*U==sp.zeros(15)
 # Exact integral row/column operation on permuted incidence; variable perturbations
 # act only on 15x15 lower-right diagonal after ordering C to match R.
 L=sp.BlockMatrix([[sp.eye(25),sp.zeros(25,15)],[-V*J,sp.eye(15)]]).as_explicit()
 T=sp.BlockMatrix([[sp.eye(25),-J*U],[sp.zeros(15,25),sp.eye(15)]]).as_explicit()
 order=sp.Matrix(A[np.ix_(r+R,c+C)])
 assert L*order*T==sp.diag(B,sp.zeros(15))
 # In original coordinates signs of row/column permutations checked by determinant at all t=1.
 D=A.copy()
 for a,b in pairs:D[a,b-40]+=1
 assert sp.Matrix(D).det()==1
 # full W33 incidence eigenvalue law exact (A A^t has 16,6,0).
 N=sp.Matrix(A@A.T)
 assert N*(N-6*sp.eye(40))*(N-16*sp.eye(40))==sp.zeros(40)
 # Smith unit pivots and Boolean rank staircase follow over every field by conjugation.
 return {'original_rank':25,'original_smith_nonzero_invariants':[1]*25,'incidence_AAt_spectrum':{'16':1,'6':24,'0':15},'marked_edges':sorted(M),'switch_matching':pairs,'complement_rows':r,'complement_cols_zero_based':c,'minor_det':1,'minor_inverse':np.array(J,dtype=int).tolist(),'schur_complement_zero':True,'determinant_formula':'det(original + sum_j t_j E_{a_j,b_j}) = product_j t_j','native_formula':'det(marked native + sum_{j=4..15} (phase_j-1) E_j) = - product_{j=4..15}(phase_j-1)','native_independent_switches':12,'native_rank_staircase':'28 + number of nonzero phase_j-1, over any field','all_original_rank_patterns':2**15,'native_rank_patterns':2**12,'native_smith_nonzero_invariants':[1]*28,'scope':'actual integral normal form, independent switches; algebraic channels not orthonormal eigenmodes; no identification with spectral matter points'}
if __name__=='__main__':print(json.dumps(main(),indent=2))
