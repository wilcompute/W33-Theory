from fractions import Fraction as Q

eta=(-1,1,1,1)
def dot(p,q): return sum(e*u*v for e,u,v in zip(eta,p,q))
def add(p,q): return tuple(u+v for u,v in zip(p,q))
def lower(p): return tuple(e*u for e,u in zip(eta,p))
def trace(T): return sum(e*T[i][i] for i,e in enumerate(eta))
def contract(A,B): return sum(eta[i]*eta[j]*A[i][j]*B[i][j] for i in range(4) for j in range(4))

def insertion(p,k):
    q=add(p,k)
    q2=dot(q,q)
    assert q2
    u,v=lower(p),lower(k)
    T=[[-u[i]*v[j]-u[j]*v[i]+(eta[i]*dot(p,k) if i==j else 0)
        for j in range(4)] for i in range(4)]
    assert all(sum(q[i]*T[i][j] for i in range(4))==0 for j in range(4))
    h=[[2*(T[i][j]-(Q(1,2)*eta[i]*trace(T) if i==j else 0))/q2
        for j in range(4)] for i in range(4)]
    w=lower(q)
    d=[sum(q[i]*h[i][j] for i in range(4)) for j in range(4)]
    Ricci=[[Q(1,2)*(q2*h[i][j]-w[i]*d[j]-w[j]*d[i]+w[i]*w[j]*trace(h))
            for j in range(4)] for i in range(4)]
    return Ricci

def channels(p):
    p1,p2,p3,p4,*out=p
    assert all(dot(k,k)==0 for k in p)
    assert all(sum(k[i] for k in p)==0 for i in range(4))
    R1=insertion(p1,p3);R2=insertion(p2,p4)
    direct=2*trace(R1)*trace(R2),2*contract(R1,R2)
    sij=lambda a,b:-2*dot(a,b)
    contact=(2*sij(p1,p3)*sij(p2,p4),
             sij(p1,p2)*sij(p3,p4)+sij(p1,p4)*sij(p2,p3))
    assert direct==contact
    return direct

def angle(r):
    c=(1-r*r)/(1+r*r); s=2*r/(1+r*r)
    return tuple(tuple(Q(x) for x in p) for p in ((1,0,0,1),(1,0,0,-1),(-1,-s,0,-c),(-1,s,0,c)))

def row2(r):
    val=channels(angle(r))
    st=Q(4);tt=Q(-4)*r*r/(1+r*r);ut=-st-tt
    assert val==(2*tt*tt,st*st+ut*ut)
    return val

def row3(k):
    # physical final spatial momenta form a 3-4-5 triangle
    p=((6,0,0,6),(6,0,0,-6),(-3,-3,0,0),(-4,0,-4,0),(-5,3,4,0))
    if k: p=p[:3]+(p[4],p[3])
    return channels(tuple(tuple(Q(x) for x in q) for q in p))

def det(rows):
    return rows[0][0]*rows[1][1]-rows[0][1]*rows[1][0]

if __name__=='__main__':
    R=[row2(r) for r in (Q(1,2),Q(1),Q(2),Q(3,2))]
    assert det(R[:2])==Q(-4608,25)
    print("elastic rows, κ=E=1:",*[tuple(map(str,v)) for v in R])
    print("elastic first-two determinant:",det(R[:2]))
    S=[row3(0),row3(1)]
    assert det(S)!=0
    print("inelastic rows, κ=1:",*[tuple(map(str,v)) for v in S])
    print("inelastic determinant:",det(S))
