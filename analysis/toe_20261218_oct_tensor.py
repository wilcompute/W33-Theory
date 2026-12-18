"""Real octonionic triality on three octads, separating the actual C3 and the corrected reflections."""
from pathlib import Path
from mmgroup import mat24
import numpy as np,json
p=Path(__file__)
def read(s):return json.loads(p.with_name('toe_20261218_'+s+'.json').read_text())
# Fano orientation, T(x,y,z)=Re((xy)z)
T=np.zeros((8,8,8),int)
for i in range(8):T[0,i,i]=T[i,0,i]=T[i,i,0]=1 if not i else -1
for i in range(7):
    a,b,c=[1+(i+j)%7 for j in (0,1,3)]
    T[a,b,c]=T[b,c,a]=T[c,a,b]=-1
    T[b,a,c]=T[c,b,a]=T[a,c,b]=1
assert np.array_equal(T,T.transpose(1,2,0))
assert all(np.array_equal(x@y.T+y@x.T,2*int(i==j)*np.eye(8)) for i,x in enumerate(T) for j,y in enumerate(T))
J=np.array([1]+[-1]*7)
assert np.array_equal(T,T.transpose(0,2,1)*np.einsum('i,j,k->ijk',J,J,J))
# For a factor swap, the Clifford volume element has opposite signs on the two half-spinors.
gamma=[np.block([[np.zeros_like(x),x],[x.T,np.zeros_like(x)]]) for x in T]
vol=np.linalg.multi_dot(gamma)
assert np.array_equal(vol,vol[0,0]*np.diag([1]*8+[-1]*8)) and abs(vol[0,0])==1
O=read('tomo')['octads']
out=[]
for batch in read('octad_s3'):
    for row in batch:
        phi=next(x['phi'] for x in read('mathieu') if x['index']==row['index'])
        def pull(n):
            a=mat24.m24num_to_perm(int(n))
            return np.array([phi.index(a[phi[j]]) for j in range(24)])
        P=[pull(n) for n in row['section']]
        rot=next(x for x in P if sorted(x[O[0]])==O[1])
        rot=next(x for x in P if sorted(x[O[0]])==O[1] and sorted(x[O[1]])==O[2])
        ref=next(x for x in P if sorted(x[O[0]])==O[0] and sorted(x[O[1]])==O[2])
        axes=np.array([O[0],rot[O[0]],rot[rot[O[0]]]])
        assert np.array_equal(rot[axes],axes[[1,2,0]])
        f=[O[0].index(i) for i in ref[O[0]]]
        assert np.array_equal(ref[axes],axes[[0,2,1]][:,f])
        assert np.linalg.det(np.eye(8)[f])>0
        mismatch=int(np.sum(T!=T.transpose(0,2,1)[np.ix_(f,f,f)]))
        assert mismatch
        out.append(dict(index=row['index'],axes=axes.tolist(),reflection=f,mismatch=mismatch))
p.with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
print(len(out))
