"""Standalone protected-curvature witness; NumPy only. See companion report."""
import itertools
import json
import numpy as np

STABILIZERS=('XZZXI','IXZZX','XIXZZ','ZXIXZ')

def apply(p,v):
    n=len(p); idx=np.arange(2**n); phase=np.ones(2**n,complex); flip=0
    for j,c in enumerate(p):
        mask=1<<(n-1-j)
        if c in 'YZ': phase*=1-2*((idx&mask)!=0)
        if c=='Y': phase*=1j
        if c in 'XY': flip^=mask
    out=np.empty_like(v,dtype=complex); out[idx^flip]=phase[:,None]*v
    return out

def anti(a,b):
    return sum(x!='I' and y!='I' and x!=y for x,y in zip(a,b))%2

def syndrome(p,checks):
    return tuple(anti(p,g) for g in checks)

def one_site(n):
    return ['I'*n]+['I'*j+c+'I'*(n-j-1) for j in range(n) for c in 'XYZ']

def code5():
    v=np.zeros((32,1),complex); v[0,0]=1
    for g in (*STABILIZERS,'ZZZZZ'): v=(v+apply(g,v))/2
    v/=np.linalg.norm(v)
    return np.hstack([v,apply('XXXXX',v)])

def split(p):
    i,j,k=[j for j,c in enumerate(p) if c!='I']
    a,b=['I']*len(p),['I']*len(p)
    a[i],b[i]={'X':('Y','Z'),'Y':('Z','X'),'Z':('X','Y')}[p[i]]
    a[j],b[k]=p[j],p[k]
    return ''.join(a),''.join(b)

def comp(v,w): return v.conj().T@w
def norm(x): return float(np.linalg.norm(x))

def exact_orbit_certificate(a,b,l,errors):
    n=len(a)
    checks=STABILIZERS if n==5 else tuple(g+'IIIII' for g in STABILIZERS)+tuple('IIIII'+g for g in STABILIZERS)
    sa=syndrome(a,checks)
    assert any(sa) and sa==syndrome(b,checks) and not any(syndrome(l,checks)) and anti(a,b)
    matching=[]
    for e in errors:
        if e=='I'*n: continue
        se=syndrome(e,checks); assert any(se)
        if se==sa:
            assert not anti(e,a) and not anti(e,b)
            matching.append(e)
    return matching

def loop(v,a,b,l,theta,errors):
    matching=exact_orbit_certificate(a,b,l,errors)
    av,bv=apply(a,v),apply(b,v); logical=comp(v,apply(l,v))
    assert norm(apply(a,bv)-1j*apply(l,v))<1e-12
    assert norm(comp(v,av))+norm(comp(v,bv))<1e-12
    def c(w): return np.cos(theta)*apply(a,w)+np.sin(theta)*apply(b,w)
    max_kl=max_horizontal=max_orth=0.
    for t in np.linspace(0,np.pi/2,9):
        w=np.cos(t)*v-1j*np.sin(t)*av
        u=np.cos(t)*(-1j*av)-1j*np.sin(t)*c(-1j*av)
        for f in (w,u):
            max_orth=max(max_orth,norm(comp(f,f)-np.eye(v.shape[1])))
            for e in errors:
                if e=='I'*len(a): continue
                m=comp(f,apply(e,f))
                max_kl=max(max_kl,norm(m-np.trace(m)/len(m)*np.eye(len(m))))
        max_horizontal=max(max_horizontal,norm(comp(w,apply(a,w))),norm(comp(u,c(u))))
    end=-c(av)
    target=-v@(np.cos(theta)*np.eye(len(logical))-1j*np.sin(theta)*logical)
    curvature=comp(v,apply(a,bv)-apply(b,av))
    err=norm(end-target)
    assert max(max_kl,max_horizontal,max_orth,err,norm(curvature-2j*logical))<1e-11
    return dict(A=a,B=b,L=l,theta=theta,erasure_residual=max_kl,horizontal_residual=max_horizontal,
                isometry_residual=max_orth,gate_residual=err,curvature_norm=norm(curvature),
                initial_logical=logical.real.tolist(),matching_syndrome_errors=matching),comp(v,end)

def chern(v,a,l):
    ev,vec=np.linalg.eigh(comp(v,apply(l,v))); N,M=24,12; result=[]
    for i,charge in enumerate(ev):
        u=v@vec[:,i:i+1]; av=apply(a,u)
        rings=[[np.cos(t)*u-1j*np.sin(t)*np.exp(1j*charge*phi)*av
                for phi in 2*np.pi*np.arange(N)/N] for t in np.linspace(0,np.pi/2,M+1)[1:-1]]
        triangles=[]
        for j in range(N):
            k=(j+1)%N; triangles.append((u,rings[0][j],rings[0][k]))
            for r,s in zip(rings[:-1],rings[1:]): triangles.extend([(r[j],s[j],s[k]),(r[j],s[k],r[k])])
            triangles.append((rings[-1][j],av,rings[-1][k]))
        total=sum(np.angle(np.vdot(x,y)*np.vdot(y,z)*np.vdot(z,x)) for x,y,z in triangles)/(2*np.pi)
        assert abs(total-charge)<1e-10
        result.append(float(total))
    return result

def main():
    v=code5(); errors=one_site(5)
    low=[''.join(p) for p in itertools.product('IXYZ',repeat=5) if 0<sum(c!='I' for c in p)<=2]
    assert all(any(syndrome(p,STABILIZERS)) for p in low)
    assert max(norm(comp(v,apply(p,v))) for p in low)<1e-12
    x,z='IYYIX','YIIYZ'; ax,bx=split(x); az,bz=split(z)
    reports=[]; gates=[]
    for l,a,b in ((x,ax,bx),(z,az,bz)):
        for theta in (.13,.37,np.pi/8,np.pi/4):
            report,g=loop(v,a,b,l,theta,errors); reports.append(report); gates.append(g)
    assert norm(gates[2]@gates[6]-gates[6]@gates[2])>.1
    c,d='YIIII','IIIYZ'
    assert norm(apply(c,apply(d,v))-apply(z,v))<1e-12
    vv=np.kron(v,v); ee=[p+q for p in errors for q in errors]
    ent,gate=loop(vv,az+c,bz+d,z+z,np.pi/4,ee)
    state=(gate@(np.ones(4)/2)).reshape(2,2)
    concurrence=float(2*abs(np.linalg.det(state))); assert abs(concurrence-1)<1e-12
    eye=np.eye(16,dtype=complex)
    p=(eye+apply('XXXX',eye)+apply('ZZZZ',eye)+apply('YYYY',eye))/4
    ev,w=np.linalg.eigh(p); w=w[:,ev>.5]; a,b='ZIII','IZII'
    q=comp(w,apply(a,apply(b,w)))-comp(w,apply(a,w))@comp(w,apply(b,w))
    assert np.allclose(np.linalg.eigvalsh(q),[-1,-1,1,1])
    assert norm(q-q.conj().T)<1e-12
    t=.2; moved=np.cos(t)*v-1j*np.sin(t)*apply(ax,v)
    m=comp(moved,apply(bx,moved)); assert norm(m-np.trace(m)/2*np.eye(2))>.1
    output=dict(chern_numbers=chern(v,az,z),chern_triangles=528,distance3_errors=len(low),
                single_block=reports,two_block=ent,two_block_erasure_paulis=len(ee),
                concurrence=concurrence,metric_eigenvalues=np.linalg.eigvalsh(q).tolist(),
                metric_curvature_residual=norm(q-q.conj().T),generic_distance_upper_bound=2,
                mid_arc_weight2_logical_norm=norm(m))
    print(json.dumps(output,indent=2))
    return output

if __name__=='__main__': main()
