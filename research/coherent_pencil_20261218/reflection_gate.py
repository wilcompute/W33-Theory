"""One order-four complex Peirce phase. Exact adjoint orbit certificate."""
from cubic_rigidity import *
def run():
    J,N=product()
    y=np.array(json.load(open('one_flow.json'))['point']);h=int(sum(y[:3]))
    A=np.einsum('i,ijk->jk',y,J)
    I=np.eye(27,dtype=int)
    assert not (A@(A-h*I)@(A-2*h*I)).any()
    # h^2 times reflection, + on 0,1, - on half
    S=h*h*I+2*A@(A-2*h*I)
    assert np.array_equal(S@S,h**4*I)
    rows=[]
    for G in actions():
        for j,M in enumerate(G):
            B=M.T@A@M;R=M.T@S@M
            tr=int(np.trace(S@R))
            if tr%h**4==0:continue
            K=A@B-B@A
            if not K.any():continue
            # check product rotations via minimal polynomial of K
            t=int(y@(np.r_[1,1,1,np.full(24,2)]*(y@M)))
            u=t*(h*h-t)
            H=K@K
            assert not (K@(H+u*I)@(H+4*u*I)).any()
            W=S@R
            c=2*t-h*h
            assert not ((H.astype(object)+u*I)@(H+4*u*I)@(W-h**4*I)).any()
            for a,b,d,e in [(u,4*u,c*h*h,2*h*h),(4*u,u,2*c*c-h**4,2*c)]:
                P=H.astype(object)@(H+b*I)
                assert not (P@(W-d*I-e*K)).any()
            basis=G.transpose(0,2,1)@K@G
            r=rank(map(sparse,basis))
            extra=S@basis@S
            rr=rank(map(sparse,itertools.chain(basis,extra)))
            if rr==52:
                X=h*(A-h*I);Y=A@(2*h*I-A)
                assert np.array_equal(X@X+Y@Y,h**4*I) and not (X@Y).any()
                Z=Y@K@X-X@K@Y
                imag=G.transpose(0,2,1)@Z@G
                r3=rank(map(sparse,imag))
                r4=rank(map(sparse,itertools.chain(imag,S@imag@S)))
                assert r4==26
                rows.append(dict(element=j,overlap_numerator=t,denominator=h*h,trace_numerator=tr,trace_denominator=h**4,orbit=r,augmented=rr,imaginary=r3,imaginary_augmented=r4))
                break
        else:raise ValueError('no witness')
    return rows
if __name__=='__main__':print(json.dumps(run(),indent=2))
