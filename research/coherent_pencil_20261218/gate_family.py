"""All pair rotations for all selected height-seven witnesses. Integer arithmetic."""
from cubic_rigidity import *
def run():
    J,_=product();I=np.eye(27,dtype=np.int64)
    data=json.load(open('one_flow.json'))
    Y=np.array(data['witnesses'],dtype=np.int64)
    assert len(Y)==96
    h=7
    A=np.einsum('ni,ijk->njk',Y,J)
    S=h*h*I+2*A@(A-2*h*I)
    assert not (A@(A-h*I)@(A-2*h*I)).any()
    assert not (S@S-h**4*I).any()
    # Bound entries before each potentially large integer product.
    def mul(P,Q):
        assert int(abs(P).max())*int(abs(Q).max())*27<2**63
        return P@Q
    totals=[]
    for G in actions():
        hist=Counter()
        for M in G:
            B=M.T@A@M;R=M.T@S@M
            K=A@B-B@A;W=S@R
            t=((Y@M)*Y*np.r_[1,1,1,np.full(24,2)]).sum(1)
            hist.update(map(int,t))
            assert ((0<=t)&(t<=49)).all()
            end=(t==0)|(t==49)
            assert not K[end].any()
            assert (W[~end].trace(axis1=1,axis2=2)%h**4!=0).all()
            u=(t*(49-t))[:,None,None];c=(2*t-49)[:,None,None]
            H=mul(K,K)
            P=mul(H+u*I,H+4*u*I)
            assert not mul(K,P).any() and not mul(P,W-h**4*I).any()
            assert not mul(mul(H,H+4*u*I),W-c*49*I-98*K).any()
            assert not mul(mul(H,H+u*I),W-(2*c*c-2401)*I-2*c*K).any()
        totals.append(hist)
    return dict(ordered_representatives=len(Y)*64*4,overlaps=totals)
if __name__=='__main__':print(json.dumps(run(),indent=2))
