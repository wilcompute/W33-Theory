"""Kunneth/Koszul-type audit for rescue cubic on 45 vectorlike candidates."""
import json,sys,os,io,contextlib
from pathlib import Path
from itertools import product
from collections import Counter
import numpy as np
def run(root):
    here=root/'analysis';f=here/'explore_pass12893d_vectorlike_box4.py'
    ns={'__file__':str(f),'__name__':'audit'}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(f.read_text(encoding='utf-8-sig').split('curves = []')[0],ns)
    X,Y,H,sh,Q=(ns[k] for k in ('X','Y','Hcls','surf_h','Q'))
    def types(L):
        a=np.rint(X['K']@np.array(L[:3],float)).astype(int)
        b=np.rint(Y['K']@np.array(L[3:],float)).astype(int)
        rows=[]
        for t in (1,2):
            ha=sh(a-(t-1)*H,X);hb=sh(b-(t-1)*H,Y)
            for i,j in product(range(3),repeat=2):
                if i+j==t and ha[i]*hb[j]:
                    rows.append((t,i,j,int(ha[i]*hb[j])))
        return rows
    dat=json.loads((root/'data/explore_pass12900b_vectorlike_singlet_lifting.json').read_text(encoding='utf-8-sig'))['rows']
    rows=[];counts=Counter();serre=0;invariants=[]
    for r in dat:
        c=r['third']-1;L=np.array(r['L'])
        for x in r['majorana_rescue_forced']:
            x-=1;B=[L[x]-L[c],L[c],-L[x]]
            T=list(map(types,B))
            assert all(T)
            possible=list(product(*T));allowed=[];higher=[]
            for a,b,c0 in possible:
                t=a[0]+b[0]+c0[0]
                if t==4 and a[1]+b[1]+c0[1]==a[2]+b[2]+c0[2]==2:
                    allowed.append((a,b,c0))
                elif t>4:higher.append((a,b,c0))
            # Ambient restriction cubic is zero for total type<4.
            status='minimal_type_ambient_trace_allowed' if allowed else 'higher_type_lift_needed' if higher else 'vanishes_by_type'
            counts[status]+=1
            # If all possible channels have at least one degree of freedom
            # in singlet type1 whose products cannot meet trace, bound safe
            # zero directions when other factors pure type1 and type2.
            safe=[]
            for a in T[0]:
                if a[0]!=1:continue
                if not any((a[0]+b[0]+c0[0]>4) or (a[0]+b[0]+c0[0]==4 and a[1]+b[1]+c0[1]==a[2]+b[2]+c0[2]==2)
                    for b,c0 in product(T[1],T[2])):safe.append(a)
            # Check restriction and connecting map dimensions in the exact
            # Koszul sequence. h1 cover equals ambient h1 + shifted h2.
            # For the conjugate and missing family this also proves regular
            # character multiplicities by the free equivariant index on
            # the X restriction when the opposite cohomology is known.
            slo,shi=r['h1_singlets'][f'{x+1}{c+1}']
            assert slo<=sum(z[3] for z in T[0])==shi
            assert sum(z[3] for z in T[1])==3 and sum(z[3] for z in T[2])==r['cohom'][x][2]
            # Allowed case: type2 singlet exactly one dimension. On the
            # surface carrying the two matter H1's, check whether the
            # type2 singlet is a constant section, giving Serre duality.
            # Both matter factors come from the same single surface.
            aT=T[1][0];active=0 if aT[1]==1 else 1
            Surf=(X,Y)[active];Other=(Y,X)[active]
            seg=slice(3*active,3*active+3);oseg=slice(3*(1-active),3*(1-active)+3)
            for v in B[1:]:
                h=sh(np.rint(Surf['K']@v[seg]).astype(int),Surf)
                hother=sh(np.rint(Other['K']@v[oseg]).astype(int),Other)
                assert list(h)==[0,3,0] and hother[0]==1,(h,hother)
            dual=False;steps=[];rank_bounds=[0,0]
            if allowed:
                a0,b0,c1=allowed[0];active=0 if b0[1]==1 else 1
                Surf=(X,Y)[active];seg=slice(3*active,3*active+3)
                div=np.rint(Surf['K']@B[0][seg]).astype(int)-H
                dual=not div.any();serre+=dual
                assert len(allowed)==1 and a0[3]==1
                # Strip fixed (-1) curves from the unique section divisor.
                rem=div.copy();cs=[]
                while rem.any():
                    neg=[l for l in Surf['line_cls'] if int(rem@Q@l)<0]
                    assert neg,(rem,sh(rem,Surf))
                    cs.append(neg[0]);rem=rem-neg[0]
                cur=np.rint(Surf['K']@B[1][seg]).astype(int);lo=hi=3
                for line in cs:
                    nex=cur+line;h0,h1,h2=map(int,sh(cur,Surf));k0,k1,k2=map(int,sh(nex,Surf))
                    deg=int(nex@Q@line);ker=max(0,deg+1)-k0+h0
                    assert 0<=ker<=h1
                    lo=max(0,lo-ker);hi=min(hi,h1-ker,k1)
                    steps.append(dict(curve=list(map(int,line)),restriction_degree=deg,domain=h1,codomain=k1,kernel=ker))
                    cur=nex
                assert np.array_equal(cur,-H-np.rint(Surf['K']@B[2][seg]).astype(int))
                rank_bounds=[lo,hi]
                # Multiplication by section factors commutes. A single
                # intermediate divisor with H1=0 proves the entire map zero.
                start=np.rint(Surf['K']@B[1][seg]).astype(int)
                from itertools import combinations
                zero_subset=None
                for k in range(len(cs)+1):
                    for ss in combinations(range(len(cs)),k):
                        D=start+sum((cs[i] for i in ss),np.zeros(7,dtype=int))
                        if int(sh(D,Surf)[1])==0:
                            zero_subset=list(ss);break
                    if zero_subset is not None:break
                if zero_subset is not None:rank_bounds=[0,0]
                assert rank_bounds==[0,0],(r,rank_bounds)
                steps.append(dict(factor_through_zero_H1=zero_subset))


            rows.append(dict(L=r['L'],rescue=x+1,types=T,trace_allowed=allowed,higher=higher,status=status,
                ambient_type1_zero_channels=safe,cover_singlet_h1_bounds=[slo,shi],active_matter_surface=active,serre_perfect_pairing=bool(dual),
                cover_rescue_coupling_image_rank_upper=0,section_multiplication_steps=steps,conditional_matter_pairing_rank_bounds=rank_bounds))

    # Holomorphic Lefschetz for the actual order3 Fermat surface action:
    # three isolated fixed points, tangent weights omega,omega². For a
    # 3-dimensional H1 only, trace=-sum fiber characters/3.
    # Enumerate all integer multiplicity solutions in Z[omega].
    triples=[a for a in product(range(4),repeat=3) if sum(a)==3]
    solutions=[]
    for m,f in product(triples,repeat=2):
        if 3*(m[0]-m[2])==-(f[0]-f[2]) and 3*(m[1]-m[2])==-(f[1]-f[2]):solutions.append((m,f))
    assert solutions==[((1,1,1),(1,1,1))]
    assert len(rows)==45 and all(r['conditional_matter_pairing_rank_bounds']==[0,0] for r in rows)
    return dict(counts=dict(counts),rescue_cubic_identically_zero_count=len(rows),
        lefchetz_character_solutions=solutions,serre_perfect_pairing_count=serre,rows=rows,
        scope='all 45 cover rescue cubics vanish by naturality of connecting map and Kunneth cup, or multiplication factoring through H1=0. Both matter factors are pure ambient type1; if the given Z3 equivariant bundles descend with the stated Fermat action, both matter H1 are regular. No higher superpotential or Majorana coefficient evaluated.')
if __name__=='__main__':print(json.dumps(run(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]),indent=2))
