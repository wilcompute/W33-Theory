"""Quick audit of archived certificates. Use --full to regenerate calculations.
The optimizer is only needed with --refit. Run without Python -O.
"""
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
import argparse,os,json,subprocess,sys,math
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
P=Path(__file__).resolve().parent
if not __debug__:raise SystemExit('Run without -O to enable the mathematical assertions.')

def read(s):
    return json.loads((P/f'toe_20261215_{s}_results.json').read_text())

def run(s,*args):
    print('Replaying',s,*args,flush=True)
    subprocess.run([sys.executable,str(P/f'toe_20261215_{s}.py'),*args],cwd=P,check=True)

def full(refit):
    for s in ('exact_intrinsic_cech','universal_family','anticanonical_identity','archive_comparison',
              'tetragonal_spectral_marking','spectral_w33','fermat_weights','dark_holonomy','two_e8',
              'matching_law','deck_tower','mirror_e8','hermitian_native_control','minimal_control',
              'halfturn_control','loss_threshold_exact'):
        run(s)
    run('sixth_edge39','K','24')
    for k in ('16','24'):run('certified_continuum_tail',k)
    for s in ('edge39_sign_certificate','regular_signs','all_matching_signs','integer_law',
              'charge_response','charge_inertia','collective','signed_diagnostic','phase_probe'):
        run(s)
    args=['--optimize'] if refit else []
    run('compile_roots',*args)
    run('full_gate')
    run('double_rotation',*args,'--simulate')
    run('robust',*args,'--simulate')

def audit_charge():
    from toe_20261215_spectral_w33 import graph
    from toe_20261215_charge_inertia import index
    E,M,_,_=graph()
    data=read('integer_law')
    assert data['denominator']==read('collective')['denominator']==read('charge_inertia')['denominator']==10**18
    def keyed(filename,field):
        d=read(filename)[field]
        r={tuple(row['deleted']):row for row in d}
        assert len(d)==len(r)==31
        return r
    D=keyed('charge_inertia','rows')
    Z=keyed('collective','rows')
    L=keyed('integer_law','results')
    O=keyed('matching_law','orbits')
    assert D.keys()==L.keys()==Z.keys()==O.keys()
    counts=Counter();hist=Counter()
    for m,row in O.items():
        scale=row['orbit_size']
        assert scale*row['stabilizer']==51840
        assert L[m]['orbit_size']==D[m]['orbit_size']==Z[m]['orbit_size']==scale
        low={v for i in m for v in E[i]}
        assert len(low)==6
        V=sorted(set(range(80))-low)
        adj=[{a+b-v for j,(a,b) in enumerate(E) if j not in m and v in (a,b)} for v in range(80)]
        target={e for e,(a,b) in enumerate(E) if a in V and b in V}
        assert {t[0] for t in L[m]['intervals']}==target
        negative=[]
        for e,lo,hi in L[m]['intervals']:
            a,b=E[e]
            k=sorted([len(adj[a]&low),len(adj[b]&low)])
            assert lo<=hi and lo*hi>0 and (hi<0)==(k==[1,2])
            if hi<0:negative.append(e)
        assert negative==L[m]['negative']==Z[m]['negative_dipoles']
        assert len(negative)<=1
        counts['negative']+=len(negative)*scale
        counts['links']+=len(target)*scale
        counts['matchings']+=scale
        counts['dipoles']+=math.comb(74,2)*scale
        assert len(D[m]['intervals'])==len(target)+74
        A=np.zeros((74,74),np.int64)
        B=A.copy()
        for a,b,x,y in D[m]['intervals']:
            i,j=V.index(a),V.index(b)
            assert 0<x<=y and A[i,j]==0
            A[i,j]=A[j,i]=x;B[i,j]=B[j,i]=y
        assert np.all(A.diagonal()>0)
        for e in target:
            a,b=E[e]
            i,j=V.index(a),V.index(b)
            assert A[i,j]>0
            lo=int(A[i,i]+A[j,j]-2*B[i,j])
            hi=int(B[i,i]+B[j,j]-2*A[i,j])
            assert lo*hi>0 and (hi<0)==(e in negative)
        # Recenter the interval independently and test exact endpoint
        # inertia using integer congruences for both Loewner bounds.
        C=(A+B)//2
        R=np.diag(np.sum(B-C,axis=1))
        n=index(C-R)[0]
        assert n==index(C+R)[0]==D[m]['index_lower']==D[m]['index_upper']
        hist[n]+=scale
        q=Z[m]['neutral_vector']
        assert len(q)==80 and sum(q)==0 and all(q[v]==0 for v in low)
        z=np.array([q[v] for v in V],object)
        p=np.outer(z,z)
        bound=int(np.maximum(p*A,p*B).sum())
        assert bound==Z[m]['upper']<0
        # Test archived upper polynomials at the proposed endpoints and
        # any internal extremum. The source constructs them from all entries.
        a,b,c=Z[m]['quadratic_upper']
        points=[F(11,50),F(13,20)]
        if c<0 and points[0]<F(-b,2*c)<points[1]:points.append(F(-b,2*c))
        assert max(a+b*t+c*t*t for t in points)<0
    assert counts==dict(negative=77760,links=83077920,matchings=596160,dipoles=1610228160)
    assert hist=={1:17280,2:116640,3:103680,4:69120,5:289440}
    assert L[tuple(sorted(M))]['negative']==[39]
    print('PASS exact charge certificates',dict(counts),dict(hist))

def audit_geometry():
    import sympy as sp
    c=read('anticanonical_identity')
    assert c['image_rank']==4 and c['kernel_rank']==20 and c['character_ranks']==[2,1,1]
    assert c['mixed_character_control']['j']=='884736/343'
    assert [t['projective_points'] for t in read('archive_comparison')['rows']]==[10173,9828,9828]
    assert read('spectral_w33')['element_count']==648
    assert read('fermat_weights')['weyl_order']==51840
    assert read('deck_tower')['orders']=={'2':192,'3':648,'6':5184}
    R=read('two_e8');L=read('mirror_e8')
    assert all(t['conjugate_span']==66 for t in R['reflection_tests'])
    assert L['closure']['span']==45
    for a in R['surviving_charts']+L['left_frames']:
        assert sp.Matrix(a['cartan']).det()==1
    assert read('phase_probe')['distinct_walk_histograms']==4
    assert read('edge39_sign_certificate')['strictly_negative']
    assert read('loss_threshold_exact')['correctable_total']==2**24
    print('PASS archived geometry and error model')

def audit_controls():
    for s in ('compile_roots','double_rotation','robust'):run(s)
    a=read('double_replay')['replays']
    b=read('robust_replay')['replays']
    assert [v['gain'] for v in a]==[v['gain'] for v in b]==[1.,1.001,.999]
    assert max(a[0]['full_state_error'],b[0]['full_state_error'])<1e-6
    assert all(v['orthogonality_defect']<1e-8 for v in a+b)
    print('Full graph results at the two nonzero gain offsets',
          [x['full_state_error']/y['full_state_error'] for x,y in zip(a[1:],b[1:])])
    print('PASS independent projected multiplication and saved full replay checks')

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--full',action='store_true',help='regenerate results in this checkout, including full waveforms')
    ap.add_argument('--refit',action='store_true',help='additionally reoptimize all angle sequences (requires --full)')
    args=ap.parse_args()
    if args.refit and not args.full:ap.error('--refit requires --full')
    if args.full:full(args.refit)
    audit_geometry()
    audit_charge()
    audit_controls()
