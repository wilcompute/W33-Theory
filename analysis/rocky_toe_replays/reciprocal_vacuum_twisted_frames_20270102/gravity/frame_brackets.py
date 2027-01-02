"""Frobenius test of natural volume-averaged discrete tangent shifts on curved PL graph."""
import itertools as it
import json
from pathlib import Path
import sympy as s

def slopes(v,T,h):
    data=[]
    for t in T:
        a,b,c,d=t;U=s.Matrix.hstack(v[b]-v[a],v[c]-v[a],v[d]-v[a]);dU=U.det();inv=U.inv();L=inv.T*s.Matrix([h[b]-h[a],h[c]-h[a],h[d]-h[a]])
        data.append((t,U,inv,abs(dU),L))
    out=[]
    for i in range(len(v)):
        cells=[c for c in data if i in c[0]]
        weight=sum(c[3]for c in cells)
        out.append((sum((vol*L for t,U,inv,vol,L in cells),s.zeros(3,1))/weight,cells,weight))
    return out
def derivative(cells,weight,R,dv,dh):
    D=s.zeros(3,1)
    for t,U,inv,vol,L in cells:
        a,b,c,d=t;dU=s.Matrix.hstack(dv[b]-dv[a],dv[c]-dv[a],dv[d]-dv[a]);dvol=vol*s.trace(inv*dU)
        dL=inv.T*(s.Matrix([dh[b]-dh[a],dh[c]-dh[a],dh[d]-dh[a]])-dU.T*L)
        D+=vol*dL+dvol*(L-R)
    return D/weight

def case(vv,T,h,tag):
    v=[s.Matrix(x)for x in vv];h=list(map(s.Rational,h));T=[tuple(sorted(t))for t in T]
    info=slopes(v,T,h);inside=[i for i in range(4,len(v))]
    labels=list(it.product(inside,range(3)));dR={}
    for v0,j in labels:
        dv=[s.zeros(3,1)for _ in v];dh=[s.Rational(0)for _ in v]
        dv[v0][j]=1;dh[v0]=info[v0][0][j]
        for w in inside:
            R,cells,weight=info[w]
            dR[(v0,j,w)]=derivative(cells,weight,R,dv,dh)
    cols=[];first=None;nonzero=0;maxval=0.;active=set()
    for (i,a),(j,b) in it.combinations(labels,2):
        vec=s.zeros(len(inside),1)
        vec[inside.index(j)]+=dR[(i,a,j)][b]
        vec[inside.index(i)]-=dR[(j,b,i)][a]
        if any(vec):
            assert i!=j;active.add(tuple(sorted((i,j))))
            nonzero+=1;maxval=max(maxval,max(abs(float(val))for val in vec))
            if first is None:first=dict(generators=[[i,a],[j,b]],vertical_bracket=[str(x)for x in vec])
        cols.append(vec)
    brackets=s.Matrix.hstack(*cols)if cols else s.zeros(len(inside),0)
    rank=brackets.rank()
    # I=∫_base φ dx. For fixed boundary, derivative is
    # sum_v starVolume_v/24 (δφ_v − R_v·δx_v) since each det=6*vol.
    # Thus all T and their brackets preserve I.
    weights=s.Matrix([[info[i][2]/24 for i in inside]])
    assert weights*brackets==s.zeros(1,brackets.cols)
    remain=set(inside);components=[]
    while remain:
        seen={remain.pop()};last=set()
        while seen!=last:
            last=seen.copy()
            for a,b in active:
                if a in seen or b in seen:seen.update((a,b))
        remain-=seen;components.append(sorted(seen))
    assert rank==len(inside)-len(components)
    # Direct symbolic derivative of I under every tangent generator.
    for i,a in labels:
        dv=[s.zeros(3,1)for _ in v];dh=[s.Rational(0)for _ in v]
        dv[i][a]=1;dh[i]=info[i][0][a]
        DI=s.Rational(0)
        for t in T:
            x,y,z,d=t;U=s.Matrix.hstack(v[y]-v[x],v[z]-v[x],v[d]-v[x]);dU=s.Matrix.hstack(dv[y]-dv[x],dv[z]-dv[x],dv[d]-dv[x])
            vol=abs(U.det());dvol=vol*s.trace(U.inv()*dU)
            DI+=(dvol*sum(h[k]for k in t)+vol*sum(dh[k]for k in t))/24
        assert DI==0
    I=sum(abs(s.Matrix.hstack(*(v[j]-v[t[0]]for j in t[1:])).det())*sum(h[k]for k in t)/24 for t in T)
    # Check exact derivative for a selected tangent direction by symbolic rational differentiation at zero.
    if labels:
        i,a=labels[0];t=s.symbols('t');vv2=[q.copy()for q in v];hh=h.copy();vv2[i][a]+=t;hh[i]+=t*info[i][0][a]
        # no Abs symbolic; use old orientation to choose sign locally.
        def eval_gradient_at(w):
            num=s.zeros(3,1);den=0
            for cell,UU,inv,vol,L in info[w][1]:
                x,y,z,d=cell;U=s.Matrix.hstack(vv2[y]-vv2[x],vv2[z]-vv2[x],vv2[d]-vv2[x]);W=s.sign(UU.det())*U.det()
                rr=U.T.inv()*s.Matrix([hh[y]-hh[x],hh[z]-hh[x],hh[d]-hh[x]])
                num+=W*rr;den+=W
            return (num/den).diff(t).subs(t,0).applyfunc(s.simplify)
        for w in inside:assert eval_gradient_at(w)==dR[(i,a,w)]
    # common normal to ALL incident tetra 3-planes must be parallel to each (-gradφ,1)
    cs=[]
    for i in inside:
        normals=s.Matrix.hstack(*[s.Matrix(list(-L)+[1])for _,_,_,_,L in info[i][1]])
        cs.append(int(normals.rank()==1))
    out=dict(tag=tag,interior_vertices=len(inside),tangent_directions=len(labels),pair_checks=len(cols),nonclosing_pairs=nonzero,normal_bracket_rank=rank,max_vertical_bracket=maxval,first_witness=first,common_cell_normal_vertices=sum(cs),integrated_height=str(I),integrated_height_gradient=[str(x)for x in weights],tangent_and_bracket_span_rank=len(labels)+rank,full_embedding_dimension=4*len(inside),integrated_height_checks=len(labels),active_bracket_edges=sorted(active),active_bracket_components=components)
    print(out,flush=True);return out

def main():
    R=s.Rational;v=[[0,0,0],[1,0,0],[0,1,0],[0,0,1],[R(1,10),R(1,5),R(3,10)]]
    T=[tuple(i for i in range(5)if i!=j)for j in range(4)]
    rows=[]
    for depth in range(1,5):
        if depth>1:
            t=T[0];weights=[R(w,11)for w in (1,2,3,5)];v.append([sum(a*v[j][i]for a,j in zip(weights,t))for i in range(3)])
            T=T[1:]+[tuple(sorted(tuple(a for a in t if a!=b)+(len(v)-1,)))for b in t]
        for curved in (False,True):
            h=[R(0)]*4+[R((-1)**k,k+5)for k in range(depth)] if curved else [sum(x*R(a,17)for x,a in zip(p,(1,2,3)))for p in v]
            d=case(v,T,h,f'{"curved"if curved else"affine"}-{depth}')
            if not curved:assert d['nonclosing_pairs']==0 and d['common_cell_normal_vertices']==depth
            rows.append(d)
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(cases=rows),indent=2)+'\n')
if __name__=='__main__':main()
