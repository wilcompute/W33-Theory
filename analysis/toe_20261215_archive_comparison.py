"""Direct reduction of the characteristic-zero tensors into the old frames.
Point counts use projective coordinate enumeration and no j-invariant formula.
"""
import json
from pathlib import Path
import numpy as np
from toe_20261215_exact_intrinsic_cech import T,red
from toe_20261215_universal_family import unser
from toe_20261215_spectral_w33 import read
P=Path(__file__).parent
p=10009

def count(row):
    # [1:x:y], [0:1:y] and [0:0:1]
    terms=[(a['exponents'],red(unser(a['Qomega']))) for a in row['coefficients']]
    v=np.arange(p,dtype=np.int64)
    powers=np.array([v**i%p for i in range(4)])
    ans=sum(int(k==3 and t!=0) for (i,j,k),t in terms)==0
    inf=sum(t*powers[k] for (i,j,k),t in terms if not i)
    N=int(ans)+int(np.count_nonzero(inf%p==0))
    for j in range(p):
        N+=int(np.count_nonzero(sum((t*powers[b,j]%p)*powers[c] for (a,b,c),t in terms)%p==0))
    return N

def main():
    t=np.vectorize(red)(T)
    d=read('actual_flag_cubic')
    assert np.array_equal(t,d['base_cup_tensor'])
    rows=[]
    for a,b,c,cur in zip(d['rows'],read('exact_intrinsic_cech')['rows'],
                         read('intrinsic_plane_cup')['rows'],read('family_cm_twists')['family_curves'],strict=True):
        assert a['char']==b['char']==c['char']==cur['char']
        s=np.array([[[red(unser(q)) for q in row] for row in h] for h in b['YYZ']])
        X=np.array(a['x_y_coordinates'])[:,:,1]
        Z=np.array(a['z_quotient_duals'])
        def tr(A,B,C):
            return np.einsum('ijk,ai,bj,ck->abc',A,B,C,Z)%p
        F=tr(t,X[:,:3],X[:,3:])
        D=(tr(s,X[:,3:],X[:,3:])+F+F.transpose(1,0,2))%p
        old=np.array([q['value'] for q in c['yyz_tensor']]).reshape(3,3,3)
        assert np.array_equal(D,old)
        N=count(b)
        assert N==cur['point_count']
        rows.append(dict(character=a['char'],YYZ_matches=D.size,projective_points=N,trace=p+1-N))
    return dict(prime=p,base_tensor_matches=t.size,rows=rows)
if __name__=='__main__':
    r=main()
    print(r)
    (P/'toe_20261215_archive_comparison_results.json').write_text(json.dumps(r,indent=2)+'\n')
