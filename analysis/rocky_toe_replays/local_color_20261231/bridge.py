"""Electric flux probabilities and the protected double star."""
from cuts import *
import sympy as s

def sectors(t):
    # On three fundamental colors only singlet and octet occur in the full singlet.
    # On three doublets the symmetric projection selects j=3/2.
    I=s.eye(6)
    a,b,c=[s.Matrix(P[e]) for e in combinations(t,2)]
    F=(I-a-b-c+a*b+b*a)/6
    assert F*F==F
    # In both pentad frames the selected projector is F.
    rows=[]
    for col,weak in product((0,1),repeat=2):
        C=[F,I-F][col] # 0 means color singlet
        W=[I-F,F][weak] # 1 means weak 3/2
        U,V=s.Matrix(A),s.Matrix(B)
        tr=lambda X,Y:s.trace(X.T*C*Y*W)
        rows.append(s.Matrix([[tr(U,U)/144,tr(U,V)/s.sqrt(144*48)],
                              [tr(V,U)/s.sqrt(144*48),tr(V,V)/48]]))
    assert sum(rows,s.zeros(2))==s.eye(2)
    return rows
def run2():
    out=[]
    for t in combinations(range(6),3):
        if 0 not in t:continue
        mats=sectors(t)
        scalar=lambda M:M==s.eye(2)*s.trace(M)/2
        c=mats[2]+mats[3];w=mats[1]+mats[3]
        assert scalar(c) and scalar(w)
        gap=s.simplify(s.sqrt(s.trace(mats[3])**2-4*mats[3].det()))
        out.append([t,str(c[0,0]),str(w[0,0]),str(mats[3][0,0]),str(gap)])
    return out
if __name__=='__main__':print(json.dumps(run2(),indent=2))
