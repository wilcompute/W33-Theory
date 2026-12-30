"""Clock-depth quotient and local-response counterexamples; run python engine.py."""
import json
import numpy as np
from scipy.linalg import expm
import sympy as sp

rng = np.random.default_rng(20261230)
Q = np.diag([2.,2.,2.],1)+np.diag([2.,2.,2.],-1)
layers=[list([0]),list(range(1,5)),list(range(5,9)),list([9])]
V=np.zeros((10,4))
for j,L in enumerate(layers): V[L,j]=1/np.sqrt(len(L))
def graph(B):
    H=np.zeros((10,10),complex)
    H[0,1:5]=H[1:5,0]=1
    H[1:5,5:9]=B
    H[5:9,1:5]=B.conj().T
    H[9,5:9]=H[5:9,9]=1
    return H
def circ(row):
    return np.array([np.roll(row,k) for k in range(4)])
def unitary(d):
    Z=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    U,R=np.linalg.qr(Z)
    return U@np.diag(np.diag(R)/abs(np.diag(R)))
def maxerr(a,b): return float(np.max(np.abs(a-b)))
def run():
    errors={"quotient":0.,"all_depth":0.,"inverse_hopping":0.,
            "matter_intertwiner":0.,"instrument_branch":0.,"local_flux_response":0.,
            "dark_singular_values":0.,"isospectral_pair":0.}
    rows=[]
    Bcycle=circ([1,1,0,0])
    Bblocks=np.kron(np.eye(2,dtype=int),np.ones((2,2),int))
    topology=[]
    for B in [Bcycle,Bblocks]:
        H=graph(B)
        assert np.array_equal(H,H.conj().T)
        assert np.allclose(H@V,V@Q)
        p=[int(np.real(np.linalg.matrix_power(H,k)[1,1])) for k in range(0,9,2)]
        # Number of ordered rectangles /4 in bipartite middle graph.
        c4=sum(int(x*(x-1)//2) for i in range(4) for j in range(i) for x in [B[i]@B[j]])
        topology.append({"middle_four_cycles":c4,"local_even_moments_0_2_4_6_8":p,
                         "edges":int(np.count_nonzero(H)//2)})
    assert topology[0]["middle_four_cycles"]==0 and topology[1]["middle_four_cycles"]==2
    assert topology[0]["edges"]==topology[1]["edges"]==16
    assert topology[0]["local_even_moments_0_2_4_6_8"][2]!=topology[1]["local_even_moments_0_2_4_6_8"][2]
    matrices=[graph(Bcycle),graph(Bblocks)]
    for th in np.linspace(-np.pi,np.pi,17):
        z=np.exp(1j*th)
        B=circ([1,1,z,-z])
        H=graph(B); matrices.append(H)
        sv2=np.sort(np.linalg.svd(B,compute_uv=False)**2)
        expected=np.sort([4,4,4+4*np.sin(th),4-4*np.sin(th)])
        errors["dark_singular_values"]=max(errors["dark_singular_values"],maxerr(sv2,expected))
        errors["isospectral_pair"]=max(errors["isospectral_pair"],
              maxerr(np.linalg.eigvalsh(H),np.linalg.eigvalsh(H.conj())))
        # Peierls source on one labelled internal edge, leaving every other coupling fixed.
        def mu4(phi):
            K=H.copy()
            K[1,7]*=np.exp(1j*phi); K[7,1]=K[1,7].conj()
            return np.real(np.linalg.matrix_power(K,4)[0,0])
        for ph in [-.8,-.2,0,.4,1.2]:
            exact=28+abs(2+(np.exp(1j*ph)-1)*z)**2
            errors["local_flux_response"]=max(errors["local_flux_response"],abs(mu4(ph)-exact))
        rows.append({"theta":float(th),"middle_singular_squared":sv2.tolist(),
                     "fourth_moment":float(mu4(0)),"dmu4_dphi":float(-4*np.sin(th)),
                     "d2mu4_dphi2":float(2-4*np.cos(th)),
                     "energy_spectrum":np.linalg.eigvalsh(H).tolist()})
    # Even if clock depth is interrogated repeatedly, arbitrary controlled qutrit
    # interventions and a reference on the accessible sector cannot expose dark space.
    # Use random qutrit cumulative history and a two-level reference.
    d=6
    U=[np.kron(unitary(3),np.eye(2)) for _ in range(4)]
    G=np.zeros((10*d,10*d),complex); F=np.zeros((4*d,4*d),complex)
    for j,L in enumerate(layers):
        F[j*d:(j+1)*d,j*d:(j+1)*d]=U[j]
        for x in L: G[x*d:(x+1)*d,x*d:(x+1)*d]=U[j]
    W=np.kron(V,np.eye(d))
    # W maps physical radial state with payload to full physical space.
    hq=F@np.kron(Q,np.eye(d))@F.conj().T
    state=rng.normal(size=d)+1j*rng.normal(size=d);state/=np.linalg.norm(state)
    begin=np.r_[state,np.zeros(3*d)]
    depth_checks=instrument_checks=source_checks=0
    source_error=0.
    for H in matrices:
        errors["quotient"]=max(errors["quotient"],maxerr(H@V,V@Q))
        # Three finite Peierls source samples recover every complex coupling
        # of magnitude at most one, including absent links.
        for i in range(1,5):
            for j in range(5,9):
                def source_moment(a):
                    K=H.copy();K[i,j]*=a;K[j,i]=K[i,j].conj()
                    return np.real(np.linalg.matrix_power(K,4)[0,0])
                y=-(source_moment(1j)-source_moment(-1j))/8
                u=(source_moment(-1)-32)/4
                x=1-np.sqrt(max(0.,1-y*y+u))
                source_error=max(source_error,abs(x+1j*y-H[i,j]))
                source_checks+=1
        for t in [0,.03,.2,.7,1.3,2.5]:
            x=expm(-1j*t*H)[:,0];y=expm(-1j*t*Q)[:,0]
            p=np.array([sum(abs(x[L])**2) for L in layers])
            errors["all_depth"]=max(errors["all_depth"],maxerr(p,abs(y)**2))
            depth_checks+=4
        full=G@np.kron(H,np.eye(d))@G.conj().T
        errors["matter_intertwiner"]=max(errors["matter_intertwiner"],maxerr(full@W,W@hq))
        # Six random adaptively chosen depth/target Kraus operators; compare all
        # components for one sampled conditioned branch per stage, unnormalized.
        x=W@begin;y=begin.copy()
        for k in range(6):
            t=.05+.3*rng.random()
            x=expm(-1j*t*full)@x;y=expm(-1j*t*hq)@y
            K=np.zeros_like(full);kq=np.zeros_like(hq)
            for j,L in enumerate(layers):
                X=np.kron(unitary(3),np.eye(2))*np.sqrt(.2+.7*rng.random())
                kq[j*d:(j+1)*d,j*d:(j+1)*d]=X
                for a in L: K[a*d:(a+1)*d,a*d:(a+1)*d]=X
            x=K@x;y=kq@y
            errors["instrument_branch"]=max(errors["instrument_branch"],maxerr(x,W@y))
            instrument_checks+=1
    # Leading moments reconstruct positive quotient hoppings exactly.
    qs=[sp.Rational(2,3),sp.Rational(5,4),sp.Rational(7,9),sp.Rational(11,5)]
    T=sp.zeros(5)
    for j,q in enumerate(qs):T[j,j+1]=T[j+1,j]=q
    C=[sp.Integer(1)]
    reconstructed=[]
    for j in range(1,5):
        cj=(T**j)[j,0]**2/sp.factorial(j)**2
        C.append(cj)
        qj=sp.sqrt(C[j]/C[j-1])*j
        assert qj==qs[j-1]
        reconstructed.append(str(qj))
    # Exact integer complex checks for three oriented phases and a discrete probe.
    exact_cases=0
    for z in [1,-1,sp.I,-sp.I]:
        B=sp.Matrix(4,4,lambda i,j:[1,1,z,-z][(j-i)%4])
        H=sp.zeros(10)
        for i in range(1,5):H[0,i]=H[i,0]=1
        for i in range(5,9):H[i,9]=H[9,i]=1
        for i in range(4):
            for j in range(4):
                H[i+1,j+5]=B[i,j];H[j+5,i+1]=sp.conjugate(B[i,j])
        Vr=sp.Matrix(V).applyfunc(sp.nsimplify)
        assert H*Vr==Vr*sp.Matrix(Q).applyfunc(sp.nsimplify)
        assert sp.expand((H**4)[0,0])==32
        for a in [1,-1,sp.I,-sp.I]:
            K=H.copy();K[1,7]*=a;K[7,1]=sp.conjugate(K[1,7])
            desired=28+sp.expand((2+(a-1)*z)*sp.conjugate(2+(a-1)*z))
            assert sp.expand((K**4)[0,0]-desired)==0
            exact_cases+=1
    assert source_error<2e-7,source_error
    assert max(errors.values())<2e-12,errors
    return {"errors":errors,"depth_probability_checks":depth_checks,
            "coherent_instrument_branch_checks":instrument_checks,
            "exact_flux_source_checks":exact_cases,
            "source_reconstruction_edges":source_checks,"source_reconstruction_error":source_error,
            "reconstructed_hoppings":reconstructed,
            "unsigned_topology":topology,"phase_cases":rows,
            "logical_scope":"Net depth only; supplied graph Hamiltonian, local source and continuous generator parameter."}
if __name__=="__main__": print(json.dumps(run(),indent=2))
