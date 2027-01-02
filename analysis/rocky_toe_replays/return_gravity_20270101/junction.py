from cell import *
# Hard core Y with two identical occupied leaves carrying an internal doublet.
# The only closed exchange on the two-particle configuration hexagon.
moves=[(1,0),(0,3),(2,0),(0,1),(3,0),(0,2)]
def transport(fermion):
    occ={1:'a',2:'b'}
    phase=1
    for i,j in moves:
        assert i in occ and j not in occ
        between=sum(min(i,j)<k<max(i,j) for k in occ)
        if fermion:phase*=(-1)**between
        occ[j]=occ.pop(i)
    assert occ=={1:'b',2:'a'}
    return phase
def test():
    # Pair ordering represented by the projected internal transposition.
    P=proj(0,1)
    assert np.allclose(P,Z)
    perm=np.eye(4)[[0,2,1,3]]
    out=[]
    for f in [False,True]:
        U=transport(f)*perm
        for i in [0,1]:
            state=np.eye(4)[:,3*i]
            assert np.allclose(U@state,(-1)**int(f)*state)
            out.append([f,int(round(P[i,i])),int(round(state@U@state))])
    assert np.allclose(U@np.kron(P,P),np.kron(P,P)@U)
    return out
if __name__=='__main__':
    out=test()
    print(out)
    (p/'junction.json').write_text(json.dumps(out)+'\n')
