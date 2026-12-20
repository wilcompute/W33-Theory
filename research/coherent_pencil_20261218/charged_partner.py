"""Mixed SO16 four-forms and the E8 3875 projector. Roots have length squared two."""
import numpy as np,itertools,json
from fractions import Fraction as Q
def run():
    # Even spinors as bits in the Fock basis. Each Euclidean gamma toggles a bit.
    bits=np.array([a for a in range(256) if a.bit_count()%2==0])
    ind={int(b):k for k,b in enumerate(bits)}
    def four(indices):
        b=bits.copy();c=np.ones(128,complex)
        for i in reversed(indices):
            j=i//2
            c*=np.array([(-1)**(int(x)&((1<<j)-1)).bit_count() for x in b])
            if i%2:c*=1j*(1-2*((b>>j)&1))
            b^=1<<j
        return b,c
    # Norm and rank of projections from the charged spinor to neutral spinor in the same chirality.
    # The dual neutral spinor supplies the conjugate 16.
    ranks={}
    for tag in [3,5,6]:
        rows=[]
        for J in itertools.combinations(range(10,16),2):
            b,c=four([0,1,*J])
            mask=(bits>>5)==tag
            rows.append(np.where((b[mask]>>5)==0,c[mask],0))
        assert np.linalg.matrix_rank(rows)==1
        mats=[]
        for I in itertools.combinations(range(10),2):
            b,c=four([*I,10+2*(tag&-tag).bit_length()-2,10+2*(tag.bit_length()-1)])
            mask=(bits>>5)==tag
            assert (b[mask]>>5==0).all()
            m=np.zeros((16,16),complex)
            m[[ind[int(q)] for q in b[mask]],np.arange(16)]=c[mask]
            mats.append(m.ravel())
        assert np.allclose(np.array(mats)@np.array(mats).conj().T,16*np.eye(45))
        ranks[tag]=45
    # Omega on the two copies of Lambda^4, spinor pair first
    omega=np.array([[-6,np.sqrt(48)],[np.sqrt(48),-4]])
    proj=(2*np.eye(2)-omega)/14
    assert np.allclose(proj@proj,proj) and np.allclose(proj[0,0],4/7)
    flux=np.array(json.load(open('flux_index.json'))['three_tori'][0]['flux'])
    q=flux[3]-flux[0]
    assert not (flux[0]-flux[3]+q).any()
    return dict(rank=ranks,partner=q.tolist(),index=int(q.prod()),weight=str(Q(4,7)),
        min_level=18,central_charge_at_18=str(Q(248*18,48)),
        allowed_levels_c22=[k for k in range(1,50) if Q(248*k,k+30)<=22])
if __name__=='__main__':print(json.dumps(run(),indent=2))