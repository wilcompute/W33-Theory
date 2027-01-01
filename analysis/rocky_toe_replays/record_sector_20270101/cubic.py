"""Integer interpolation proof of the smaller four-dimensional representation's two branches."""
from charge import matrices,expansion,s,json,p
def run():
    P,G,L,K,B=matrices(5)
    assert P.rank()==8
    A,H,F=list(expansion(P,G,L,3))
    assert all(u.is_zero_matrix for u in H)
    def at(U,y):return sum((v*y**i for i,v in enumerate(U)),s.zeros(P.rows))
    for y in range(11):
        q=1+3*y*y
        R=at(A,y)
        a=s.Rational(32,9)*q
        b=s.Rational(8,9)*q**3
        Z=a*P+R*R
        assert (Z*R).is_zero_matrix and s.trace(Z)==4*a
        V=at(F,y)
        assert Z*V*Z*V*Z==-b*a*a*Z
    return dict(linear='4/3',cubic='1',nodes=11)
if __name__=='__main__':
    (p/'cubic.json').write_text(json.dumps(run(),indent=1)+'\n')
