"""Symbolic warped Einstein-Maxwell plane wave. Subtract the background Ricci tensor coefficient."""
import sympy as s,json
def run():
    u,v,x,z,y=c=s.symbols('u v x z y',real=True)
    b=s.Function('b')(y)
    E,D=[s.Function(n)(u) for n in ['E','D']]
    H=-(E**2+D**2)*(x*x+z*z)/2
    g=s.diag(0,0,b*b,b*b,1);g[0,0]=b*b*H;g[0,1]=g[1,0]=-b*b
    inv=g.inv();r=range(5)
    C=[[[s.simplify(sum(inv[i,a]*(g[a,j].diff(c[k])+g[a,k].diff(c[j])-g[j,k].diff(c[a])) for a in r)/2) for k in r] for j in r] for i in r]
    Ric=s.Matrix(5,5,lambda i,j: sum(C[a][i][j].diff(c[a])-C[a][i][a].diff(c[j])+sum(C[a][i][j]*C[d][a][d]-C[d][i][a]*C[a][j][d] for d in r) for a in r))
    bg=-(b.diff(y,2)/b+3*(b.diff(y)/b)**2)*g
    bg[4,4]=-4*b.diff(y,2)/b
    F=s.zeros(5);F[0,2]=E;F[2,0]=-E;F[0,3]=D;F[3,0]=-D
    up=inv*F*inv
    assert (F.T*up).trace().simplify()==0
    assert all(s.simplify(sum((b**6*up[i,j]).diff(c[i]) for i in r))==0 for j in r)
    T=b**2*F*inv*F.T
    assert (Ric-bg-T).applyfunc(s.simplify)==s.zeros(5)
    return dict(Ricci_equations=25,Maxwell_equations=5,F_squared=0,Tuu=str(s.simplify(T[0,0])),circular_helicity='E=D0 cos(wu), D=D0 sin(wu)')
if __name__=='__main__':print(json.dumps(run(),indent=2))