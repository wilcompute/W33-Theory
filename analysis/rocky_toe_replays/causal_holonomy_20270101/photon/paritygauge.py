#!/usr/bin/env python3
"""Encode even/odd CAR phases using integer gauge-link parity and dressed magnetic loops."""
import itertools,json,math
from collections import deque
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh

def geometry(name):
    if name=='tree':return 4,[(0,1),(0,2),(0,3)],[]
    shape={'square':(2,2),'ladder':(2,3),'cube':(2,2,2)}[name]
    coords=list(itertools.product(*(range(n) for n in shape)));ix={x:i for i,x in enumerate(coords)}
    edges=[];faces=[]
    for x in coords:
       for a in range(len(shape)):
           y=list(x);y[a]+=1
           if y[a]<shape[a]:edges.append((ix[x],ix[tuple(y)]))
    for x in coords:
      for a,b in itertools.combinations(range(len(shape)),2):
        if x[a]+1>=shape[a] or x[b]+1>=shape[b]:continue
        y=list(x);y[a]+=1;y=tuple(y);z=list(x);z[b]+=1;z=tuple(z);w=list(y);w[b]+=1;w=tuple(w)
        faces.append((ix[x],ix[y],ix[w],ix[z]))
    return len(coords),edges,faces

def setup(name,R,Np):
    nv,edges,faces=geometry(name);m=len(edges)
    B=np.zeros((nv,m),int);par=list(range(nv));tree=[];ch=[]
    def root(i):
       while par[i]!=i:i=par[i]
       return i
    for l,(i,j) in enumerate(edges):
       B[i,l]=1;B[j,l]=-1;a,b=root(i),root(j)
       if a!=b:tree.append(l);par[a]=b
       else:ch.append(l)
    C=np.zeros((m,len(ch)),int);C[ch,:]=np.eye(len(ch),dtype=int)
    C[tree,:]=np.rint(np.linalg.solve(B[1:,tree],-B[1:,ch])).astype(int)
    Ebase=np.array(list(itertools.product(range(-R,R+1),repeat=len(ch))),int)@C.T
    bg=np.zeros(nv,int);bg[:Np]=1
    states=[];idx={}
    for occ in itertools.combinations(range(nv),Np):
       no=np.array([int(i in occ) for i in range(nv)]);e0=np.zeros(m,int);e0[tree]=np.rint(np.linalg.solve(B[1:,tree],(bg-no)[1:])).astype(int)
       es=Ebase+e0;es=es[np.max(abs(es),axis=1)<=R]
       assert np.all(es@B.T==bg-no)
       for e in es:
         z=(occ,tuple(map(int,e)));idx[z]=len(states);states.append(z)
    edgeindex={tuple(edge):l for l,edge in enumerate(edges)}
    # Local edge ordering (increasing global index); the strings use only incident links.
    strings=[]
    for l,(i,j) in enumerate(edges):
       strings.append(tuple(k for k,(a,b) in enumerate(edges) if k<l and (i in (a,b) or j in (a,b))))
    loops=[]
    for f in faces:
       seq=[];delta=np.zeros(m,int)
       for i,j in zip(f,f[1:]+f[:1]):
          if (i,j) in edgeindex:l=edgeindex[i,j];sgn=1
          else:l=edgeindex[j,i];sgn=-1
          seq.append((l,sgn));delta[l]+=sgn
       assert not np.any(B@delta)
       loops.append((tuple(seq),tuple(delta)))
    return nv,edges,faces,B,bg,strings,loops,states,idx

def loop_phase(e,seq,strings):
    # A_{ji}=-A_{ij}† and actual electric shift T^±. Rightmost A acts first.
    e=list(e);phase=len(seq)%4
    for l,sgn in reversed(seq):
        phase=(phase+(2 if sgn<0 else 0)+2*sum(e[k]&1 for k in strings[l]))%4
        e[l]+=sgn
    return tuple(e),phase

def phase_certificate(size,trans,plain=False):
    adj=[[] for _ in range(size)]
    for i,j,ref,enc,kind in trans:
       diff=((0 if plain and kind=='magnetic' else enc)-ref)%4
       adj[i].append((j,diff));adj[j].append((i,(-diff)%4))
    phase=[-1]*size;components=0;bad=0
    for i in range(size):
      if phase[i]>=0:continue
      components+=1;phase[i]=0;queue=deque([i])
      while queue:
        u=queue.popleft()
        for v,d in adj[u]:
           p=(phase[u]+d)%4
           if phase[v]<0:phase[v]=p;queue.append(v)
           elif phase[v]!=p:bad+=1
    return np.array(phase),components,bad//2

def experiment(name,R,Np):
    nv,edges,faces,B,bg,strings,loops,states,idx=setup(name,R,Np);size=len(states);m=len(edges)
    trans=[];rr=[];cc=[];vv=[];local=[];matter=mag=negative=0
    diag=np.zeros(size);badpar=0;comm_checks=0;comm_bad=0
    for i,(occ,e) in enumerate(states):
      occupied=set(occ)
      no=np.array([int(k in occupied) for k in range(nv)])
      # Gauss background-corrected parity reproduces each hard-core fermion occupancy.
      parity=(bg+np.abs(B)@np.array(e))%2
      assert np.array_equal(parity,no)
      diag[i]=.37*np.dot(e,e)+.11*sum(no[a]*no[b] for a,b in edges)+.09*np.dot(no,np.arange(nv))
      for l,(a,b) in enumerate(edges):
        if a not in occupied or b in occupied:continue
        new=tuple(sorted((occupied-{a})|{b}));ee=list(e);ee[l]+=1
        if (new,tuple(ee)) not in idx:continue
        j=idx[new,tuple(ee)]
        ref=2*sum(a<x<b for x in occ)%4  # CAR sign
        enc=(3+2*sum(e[k]&1 for k in strings[l]))%4 # -i A_ab, orientation +
        trans.append((i,j,ref,enc,'matter'));matter+=1;negative+=(ref==2)
        # nontrivial supplied complex hop phases stress real + imaginary Wilson links
        t=(.23+.04*l)*np.exp(1j*np.pi*(l%4)/2)
        v=-t*(1j)**ref;w=-t*(1j)**enc
        rr.append(j);cc.append(i);vv.append(v);local.append(w)
      for seq,delta in loops:
        ee,enc=loop_phase(e,seq,strings);assert tuple(np.array(e)+delta)==ee
        if (occ,ee) not in idx:continue
        j=idx[occ,ee];trans.append((i,j,0,enc,'magnetic'));mag+=1
        rr.append(j);cc.append(i);vv.append(-.37);local.append(-.37*(1j)**enc)
      # magnetic loop commutation in the actual interior (no boundary truncation).
      for (a,da),(b,db) in itertools.combinations(loops,2):
        ea,pa=loop_phase(e,a,strings);eb,pb=loop_phase(e,b,strings)
        eab,pab=loop_phase(ea,b,strings);eba,pba=loop_phase(eb,a,strings)
        if max(max(abs(np.array(x))) for x in [ea,eb,eab,eba])>R:continue
        comm_checks+=1
        if eab!=eba or (pa+pab-pb-pba)%4:comm_bad+=1
    phase,comp,bad=phase_certificate(size,trans);assert bad==0;assert comm_bad==0
    _,barecomp,barebad=phase_certificate(size,trans,True)
    # exact diagonal phase intertwiner on every local matter and magnetic link.
    D=(1j)**phase
    H=sparse.coo_matrix((vv,(rr,cc)),shape=(size,size)).tocsr()
    J=sparse.coo_matrix((local,(rr,cc)),shape=(size,size)).tocsr()
    H=H+H.conj().T+sparse.diags(diag);J=J+J.conj().T+sparse.diags(diag)
    diff=J-sparse.diags(D)@H@sparse.diags(D.conjugate());res=float(max(abs(diff.data),default=0))
    assert res<1e-12
    # Even for colored hard-core matter, site ordering CAR phase is independent of color.
    colorcases=0
    if Np<=3 and size<1000:
      for i,j,ref,enc,kind in trans:
        if kind!='matter':continue
        occ=states[i][0];new=states[j][0]
        a=next(x for x in occ if x not in new);b=next(x for x in new if x not in occ)
        for colors in itertools.product(range(3),repeat=Np):
            # exact CAR sign in site-major mode order vs occupancy sign
            col=dict(zip(occ,colors));u=3*a+col[a];v=3*b+col[a]
            modes=[3*x+c for x,c in col.items()];inter=[x for x in modes if x!=u]
            sign=(sum(x<u for x in modes)+sum(x<v for x in inter))%2
            assert 2*sign==ref;colorcases+=1
    if size<=800:ev=np.linalg.eigvalsh(H.toarray());ew=np.linalg.eigvalsh(J.toarray());specres=float(max(abs(ev-ew)));levels=ev[:6].tolist()
    else:
        ev=np.sort(eigsh(H,k=6,which='SA',tol=1e-11,return_eigenvectors=False))
        ew=np.sort(eigsh(J,k=6,which='SA',tol=1e-11,return_eigenvectors=False))
        specres=float(max(abs(ev-ew)));levels=ev.tolist()
    return dict(graph=name,R=R,particles=Np,vertices=nv,links=m,independent_extra_edge_parity_qubits=0,
       physical_states=size,matter_forward_transitions=matter,negative_CAR_labels=negative,magnetic_forward_transitions=mag,
       connected_components=comp,encoded_holonomy_inconsistencies=bad,bare_magnetic_holonomy_inconsistencies=barebad,
       magnetic_commutation_checks=comm_checks,magnetic_commutation_failures=comm_bad,
       exact_phase_intertwiner_residual=res,spectrum_residual=specres,low_levels=levels,
       colored_site_order_CAR_checks=colorcases)

def tradeoff():
    # Derived leading-log quadratic model, independently of any numerical BZ fit.
    # Properly normalized photon residue is 1/(2 c_eff), coupling q_R²=q²/A.
    out=[]
    for ell in [10,100,1000,10000,1000000]:
        v=1.;U=1.;K=4.;chi=ell/(6*math.pi**2*v);B=v*v*chi
        for q2,label in [(1.,'fixed bare charge'),(1/ell,'inverse log charge'),(1/math.sqrt(ell),'inverse sqrt log charge')]:
            A=1/U+q2*chi;c=math.sqrt((K+q2*B)/A)
            qr=q2/A
            out.append(dict(log_scale=ell,charge_policy=label,bare_q_squared=q2,canonical_charge_squared=qr,
              positive_bare_upper=1/chi,cone_speed=c,raw_magnetic_weight_per_k=1/(2*A*c),
              canonically_normalized_weight_per_k=1/(2*c)))
    return out

def center_parity_obstruction():
    # name, color triality, weak parity, integer Y6, integer B-L3, multiplicity
    f=[('Q',1,1,1,1,6),('u^c',-1,0,-4,-1,3),('d^c',-1,0,2,-1,3),
       ('L',0,1,-3,-3,2),('e^c',0,0,6,3,1),('nu^c',0,0,0,3,1)]
    # e^c parity fixes theta/(2pi)=(2k+1)/12, enumerate every center candidate.
    cases=[]
    for a,b,k in itertools.product(range(3),range(2),range(6)):
       phase={name:(4*a*t+6*b*w+(2*k+1)*y)%12 for name,t,w,y,B,d in f}
       assert phase['e^c']==6
       assert (phase['d^c']-phase['u^c'])%12==6
       cases.append(dict(color_center=a,weak_center=b,hypercharge_angle_units_2pi_over_12=2*k+1,
                         phases_mod12=phase,all_five_charged_types_odd=all(phase[x]==6 for x in ['Q','u^c','d^c','L','e^c'])))
    assert not any(x['all_five_charged_types_odd'] for x in cases)
    anomalies={
        'B_linear':sum(B*d for _,_,_,_,B,d in f),
        'B_cubic':sum(B**3*d for _,_,_,_,B,d in f),
        'Y_squared_B':sum(y*y*B*d for _,_,_,y,B,d in f),
        'Y_B_squared':sum(y*B*B*d for _,_,_,y,B,d in f),
        'SU3_squared_B_twice_index':2*1-1-1,
        'SU2_squared_B_twice_index':3*1-3}
    assert all(v==0 for v in anomalies.values()) and all(B%2==1 for _,_,_,_,B,d in f)
    return dict(center_candidates=cases,SM_center_parity_candidates=0,fermion_types=f,
                BminusL_anomalies=anomalies,total_odd_Weyl_modes=sum(d for _,_,_,_,B,d in f))

if __name__=='__main__':
    cases=[experiment(name,R,n) for name,R,n in [('tree',2,2),('tree',2,1),('square',2,2),('square',2,1),('square',2,3),('ladder',2,2),('ladder',2,3),('cube',1,2),('cube',1,3)]]
    print(json.dumps(dict(gauge_parity_controls=cases,normalized_vacuum_tradeoff=tradeoff(),
        total_physical_states=sum(x['physical_states'] for x in cases),
        total_matter_forward=sum(x['matter_forward_transitions'] for x in cases),
        total_magnetic_forward=sum(x['magnetic_forward_transitions'] for x in cases),
        total_colored_checks=sum(x['colored_site_order_CAR_checks'] for x in cases),center_parity_analysis=center_parity_obstruction()),indent=2))
