"""Exact nonlinear shared-area cofactor lift of a PL scalar to a curved R4 graph."""
import itertools as it
import math,json
from pathlib import Path
from collections import defaultdict
import sympy as s
import numpy as np

def skew(v):
    x,y,z=v
    return s.Matrix([[0,-z,y],[z,0,-x],[-y,x,0]])
def volume(p):
    return abs(s.Matrix.hstack(*(p[j]-p[0] for j in (1,2,3))).det())/6
def regge_deficit(v,T,h):
    incidence=defaultdict(list)
    for j,t in enumerate(T):
        for e in it.combinations(t,2):incidence[e].append(j)
    boundary={e for f in {f for t in T for f in it.combinations(t,3)} if sum(set(f)<=set(t)for t in T)==1 for e in it.combinations(f,2)}
    vals=[]
    for e,ts in sorted(incidence.items()):
        if e in boundary:continue
        a,b=e;edge=np.r_[np.array(v[b]-v[a],float).ravel(),float(h[b]-h[a])]
        dihs=[]
        for j in ts:
            c,d=sorted(set(T[j])-set(e));u=np.r_[np.array(v[c]-v[a],float).ravel(),float(h[c]-h[a])];w=np.r_[np.array(v[d]-v[a],float).ravel(),float(h[d]-h[a])]
            u-=edge*np.dot(edge,u)/np.dot(edge,edge);w-=edge*np.dot(edge,w)/np.dot(edge,edge)
            theta=math.acos(np.clip(np.dot(u,w)/(np.linalg.norm(u)*np.linalg.norm(w)),-1,1))
            dihs.append(theta)
        vals.append(dict(edge=list(e),valence=len(ts),deficit=2*math.pi-sum(dihs)))
    return vals

def case(v,T,h,tag):
    v=[s.Matrix(p) for p in v];T=[tuple(sorted(t)) for t in T];h=[s.Rational(x) for x in h]
    F={f for t in T for f in it.combinations(t,3)};area={};gams=[];Cmaps=[];metrics=[];V0=0;Vphys=0
    edge_checks=0;face_checks=0;shared_checks=0;closure_checks=0
    for t in T:
        a,b,c,d=t;U=s.Matrix.hstack(v[b]-v[a],v[c]-v[a],v[d]-v[a]);g=U.T.inv()*s.Matrix([h[b]-h[a],h[c]-h[a],h[d]-h[a]])
        # cofactor inverse exact metric, independent from oriented tetra map.
        C=s.eye(3)-skew(g);det=C.det();metric=det*C.inv()*C.T.inv();assert det==1+g.dot(g);assert metric==s.eye(3)+g*g.T
        # actual positive orientation-preserving square root coframe via F=sqrt det C C^{-T}
        coframe=s.sqrt(det)*C.T.inv()
        assert s.simplify(coframe.det()-s.sqrt(det))==0
        assert s.simplify(coframe.T*coframe-metric)==s.zeros(3)
        for x,y in it.combinations(t,2):
            e=v[y]-v[x];assert e.dot(metric*e)==e.dot(e)+(h[y]-h[x])**2
            edge_checks+=1
        areas=[]
        for x,y,z in it.combinations(t,3):
            A=(v[y]-v[x]).cross(v[z]-v[x]);out=C*A
            aa=coframe*(v[y]-v[x]);bb=coframe*(v[z]-v[x]);assert s.simplify(aa.cross(bb)-out)==s.zeros(3,1)
            if (x,y,z) in area:
                assert area[(x,y,z)]==out;shared_checks+=1
            area[(x,y,z)]=out;areas.append(out)
            face_checks+=1
        # combinations order [abc, abd, acd, bcd]; oriented boundary is bcd-acd+abd-abc
        assert areas[3]-areas[2]+areas[1]-areas[0]==s.zeros(3,1);closure_checks+=1
        metrics.append(metric);Cmaps.append(C);gams.append(g)
        V0+=volume([v[i]for i in t]);Vphys+=s.sqrt(det)*volume([v[i]for i in t])
    metric_checks=0
    for i,j in it.combinations(range(len(T)),2):
        f=sorted(set(T[i])&set(T[j]))
        if len(f)!=3:continue
        a,b,c=f;U=s.Matrix.hstack(v[b]-v[a],v[c]-v[a]);assert U.T*metrics[i]*U==U.T*metrics[j]*U
        # exact nonlinear relative face map is orientation preserving, area-preserving
        assert (U.T*metrics[i]*U).det()==(U.T*metrics[j]*U).det()
        metric_checks+=1
    boundary=[f for f in F if sum(set(f)<=set(t) for t in T)==1]
    if all(h[i]==0 for f in boundary for i in f):
        for a,b,c in boundary:
            assert area[(a,b,c)]==(v[b]-v[a]).cross(v[c]-v[a])
    zero=regge_deficit(v,T,[0]*len(v));vals=regge_deficit(v,T,h)
    assert all(abs(r['deficit'])<1e-10 for r in zero)
    out=dict(tag=tag,vertices=len(v),tets=len(T),height_values=[str(x) for x in h],cofactor_identities=len(T),edge_metric_checks=edge_checks,face_cofactor_checks=face_checks,shared_area_checks=shared_checks,closure_checks=closure_checks,shared_metric_checks=metric_checks,volume_ratio=float(Vphys/V0),curvatures=vals,max_flat_deficit=max([abs(r['deficit'])for r in zero]+[0.]))
    print(out,flush=True);return out

def main():
    rows=[]
    reg=[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1],[0,0,0]]
    T=[tuple(i for i in range(5)if i!=j)for j in range(4)]
    for lam in [s.Rational(0),s.Rational(1,20),s.Rational(1,5),s.Rational(1),s.Rational(2)]:
        d=case(reg,T,[0]*4+[lam],f'regular-{lam}')
        pred=2*math.pi-3*math.acos((float(lam)**2-1)/(2+2*float(lam)**2));assert all(abs(v['deficit']-pred)<1e-12 for v in d['curvatures'])
        assert abs(d['volume_ratio']-math.sqrt(1+3*float(lam)**2))<1e-12
        d['analytic_deficit']=pred;rows.append(d)
    v=[[0,0,0],[1,0,0],[0,1,0],[0,0,1],[s.Rational(1,10),s.Rational(1,5),s.Rational(3,10)]]
    for depth in range(1,5):
        if depth>1:
            t=T[0];weights=[s.Rational(w,11)for w in (1,2,3,5)]
            v.append([sum(a*v[j][i]for a,j in zip(weights,t))for i in range(3)])
            T=T[1:]+[tuple(sorted(tuple(a for a in t if a!=b)+(len(v)-1,)))for b in t]
        h=[0]*4+[s.Rational((-1)**i,i+5)for i in range(depth)]
        rows.append(case(v,T,h,f'nested-{depth}'))
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(cases=rows),indent=2)+'\n')
if __name__=='__main__':main()
