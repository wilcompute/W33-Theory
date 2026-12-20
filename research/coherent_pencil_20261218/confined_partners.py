"""Necessary representation and anomaly checks in a trial N=1 USp(2N) sector."""
import json,numpy as np,itertools
def run():
    cases=[]
    for N in range(3,10):
        f=2*N+4
        cases.append(dict(N=N,flavours=f,pf_degree=f//2,mesons=f*(f-1)//2,
           cubic_SUf=f-4,uniform_Z3=(f%3==0),beta=3*(N+1)-f//2))
    # 10 vector flavours and two singlets. Define T(10)=1.
    uv=[(80,1,8),(16,-5,0)]
    ir=[(45,2,8),(20,-4,2),(1,-10,0)]
    def anomaly(spec):
        return [sum(d*q for d,q,t in spec),sum(d*q**3 for d,q,t in spec),sum(t*q for d,q,t in spec)]
    assert anomaly(uv)==anomaly(ir)==[0,-1920,8]
    opts=[]
    for flipV,flipS in itertools.product(range(3),range(2)):
        # positive charges for elementary spectators, neutral singlet count scanned separately
        a=uv+[(10*flipV,4,flipV),(flipS,10,0)]
        b=[(45,2,8),(10*(2-flipV),-4,2-flipV),(1-flipS,-10,0)]
        assert anomaly(a)==anomaly(b)
        g,c,m=anomaly(a)
        opts.append(dict(flipV=flipV,flipS=flipS,anomaly=[g,c,m],instant_mod3=2*m%3,
            grav_mod3=g%3,cubic_mod9=c%9,extra_charge_one=(-c)%9))
    # the missing spectator in the 1,1 case
    spec=[(45,2,8),(10,-4,1),(1,1,0)]
    g,c,m=anomaly(spec)
    assert g%3==c%9==2*m%3==0
    # build 162 monomial matrices from independent Z3 phases and permutations of sectors
    w=np.exp(2j*np.pi/3)
    err=0
    for p in itertools.permutations(range(3)):
        for a in itertools.product(range(3),repeat=3):
            U=np.eye(3)[list(p)]@np.diag(w**np.array(a))
            err=max(err,float(abs(U**2-U.conj()).max()))
    return dict(scan=cases,SU12_cubic=[8,8],U1_ledger=anomaly(uv),flips=opts,
        final_ledger=[g,c,m],phase_error=err,beta_SO10_three_sectors_plus_3x16=3*8-3*9-3*2)
if __name__=='__main__':print(json.dumps(run(),indent=2))