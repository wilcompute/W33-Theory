"""Extend the native diagonal convergence test without overwriting the K4 archive."""
import tempfile,subprocess,json
import numpy as np
from toe_20261216_multi import compute,P
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as t:
        exe=t+'/multi'
        subprocess.run(['g++','-std=c++17','-O3','-fopenmp',str(P/'toe_20261216_multi.cpp'),'-o',exe],check=True)
        V,A=compute([59,93,139],6,exe)
    old=np.load(P/'toe_20261216_multi_59_93_139.npz')
    assert np.max(abs(A[:4]-old['A']))<1e-18
    z=A[:,4].diagonal(axis1=1,axis2=2)
    print('differences',np.max(abs(np.diff(z,axis=0)),axis=1))
    (P/'toe_20261216_diagonal_results.json').write_text(json.dumps(dict(vertices=V,diagonal=z.tolist()),indent=2)+'\n')
    np.savez_compressed(P/'toe_20261216_native_K6.npz',V=V,A=A[4:])
