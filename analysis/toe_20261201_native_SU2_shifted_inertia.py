"""Bracket exact full native SU2 kernel gap and index-transition points via shifted inertia."""
from pathlib import Path
R=Path(__file__).resolve().parent.parent
f=R/'analysis'/'toe_20261201_nonabelian_native_index.py'
exec(compile(f.read_text().split('S0=make(0)')[0],str(f),'exec'))
def kernel(a,shift):
    global coeff
    bb=[];ne=0
    for j in range(T):
        w=2*np.pi*j/T
        A=base+np.kron(np.eye(80),g5@((rt*(1-np.cos(w))-m)*np.eye(4)+1j*gamma[3]*np.sin(w)))-shift*np.eye(320)
        C=A[np.ix_(ii,ii)];B=A[np.ix_(bs,ii)];e=eigvalsh(C)
        ne+=2*L*int(sum(e<0))
        bb.append(A[np.ix_(bs,bs)]-B@solve(C,B.conj().T,assume_a='her'))
    coeff=np.fft.fft(np.asarray(bb),axis=0)/T
    e=eigvalsh(make(a));return ne+int(sum(e<0))-L*T*320
rows=[]
for a in [0,.1,.2,.4,.8]:
    z=kernel(a,0);lo=0.;hi=.5
    assert kernel(a,hi)!=z or kernel(a,-hi)!=z
    for _ in range(9):
        x=(lo+hi)/2
        if kernel(a,x)==z and kernel(a,-x)==z:lo=x
        else:hi=x
    row=dict(a=a,index=z,full_gap_bracket=[lo,hi]);rows.append(row);print(json.dumps(row),flush=True)
# Set unshifted kernel once and bisect each crossing; no assertion of unique crossing.
kernel(0,0);trans=[]
for lo,hi in [(.2,.4),(.4,.8)]:
    def ind(a):return neg+int(sum(eigvalsh(make(a))<0))-L*T*320
    z=ind(lo);assert z!=ind(hi)
    for _ in range(16):
        x=(lo+hi)/2
        if ind(x)==z:lo=x
        else:hi=x
    row=dict(bracket=[lo,hi],indices=[ind(lo),ind(hi)]);trans.append(row);print(json.dumps(row),flush=True)
(R/'data'/'toe_20261201_native_SU2_shifted_inertia.json').write_text(json.dumps(dict(rows=rows,transitions=trans),indent=2)+'\n')
