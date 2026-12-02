# Fixed-time hypercharge and toron loop

Take the native W33 finite-range Wilson kernel, restrict to static spatial test links, and fix a scalar hypercharge time Wilson angle ω=.29. In the ± eigenbasis of A=iγ5γ4, H_q=[[s_q I,D_q],[D_q†,−s_q I]], with s_q=sin(qω). The equal-dimensional chiral blocks transform under identical sitewise inert-spin gauge representations. For s_q>0 set T=D_q, for s_q<0 set T=D_q†, m=|s_q|, R=sqrt(T†T+m²). The negative occupied graph frame is W=[−T(R+m)^−1;I]sqrt((R+m)/(2R)) for s_q>0; for s_q<0 interchange the two vertical blocks. The gap is at least min_q|s_q|=.285952... for q∈{1,−4,2,−3,6}, and the square-root functions are analytic on a uniform neighborhood of the spectral interval. Since T is finite-range and bounded-degree, the frame and its local functional derivatives have exponential kernels uniformly in spatial volume. Spatial gauge covariance uses gauge transformations that preserve the fixed time background. No Abelian site frame or nonabelian color frame is needed. Static compact spatial links may be varied nonperturbatively.

Under gauge transformation G, W(U^G)=G W(U)G_ref†, so A_W(V_λ)=iTr(Pλ)−iTr λ_ref, and dA_W=F. The fixed reference trace cancels for the SM, since 6(1)+3(−4)+3(2)+2(−3)+1(6)=0 and there are two inert spin components per site. The SU3×SU2 references also have trace zero. The frame is periodic along every closed spatial link loop. This directly proves global Kato holonomy matching on that spatial slice, without forcing its angle to vanish. For the native 80-site full Wilson loop (one spatial deck cell) with edge 59 winding, deck angles 93=.31 and 139=.37, edge 0 phase .13, ω=.29:
Mesh 32/64/128 forward-overlap phase +.0243099496449 / +.0238623437688 / +.0237592838536 rad. The centered derivative integral in the same orientation agrees in the continuum (+.0237811153466 at 128). Independent full occupied eigenspace determinant phases at 32 agree with graph frame by <1.1e−13 radians per irrep. Max projector entry error <8e−15. Forward overlap orientation is minus the integral of A=iTr W†dW.

At s→0, where D=U|D| remains invertible, W_+=[−U;I]/√2 and W_-=[I;−U†]/√2; W_+=W_-(−U). The polar determinant transition is the exact missing gluing datum for temporal Wilson-line winding. No statement for arbitrary temporal backgrounds, the interacting theory, or a full 4D SM measure. Comparison: https://arxiv.org/abs/hep-lat/9811032 and https://arxiv.org/abs/0709.3656.

## Replay
Append after the native odd-flux replay prefix ending just before its first results=[] line.
```python

Wplus=np.kron(np.eye(80),Up); Wminus=np.kron(np.eye(80),Um)
O=np.concatenate([Wplus,Wminus],axis=1)
inter = 0
p,l=ed[inter]
ke=g5@(-r*np.eye(4)+sum(gamma[j]*J[inter,j]/2 for j in range(3)))
bd=[(slice(4*ed[e][0],4*ed[e][0]+4),slice(4*ed[e][1],4*ed[e][1]+4)) for e in vol]
d0=[Wplus.conj().T@base@Wminus,Wplus.conj().T@np.kron(np.eye(80),g5)@Wminus]
dirs=[]
for mu,(u,v) in enumerate(bd+[ (slice(4*p,4*p+4),slice(4*l,4*l+4)) ]):
  kh=h[mu] if mu<3 else ke
  dirs.append((Wplus[u,:].conj().T @ kh @ Wminus[v,:], Wplus[v,:].conj().T @ kh.conj().T @ Wminus[u,:]))
def make(s,D):
  T=D if s>0 else D.conj().T
  val,V=eigh(T.conj().T@T,driver='evd')
  R=np.sqrt(np.maximum(val,0)+s*s)
  B=-T@(V*(1/(R+abs(s))))@V.conj().T
  Z=(V*np.sqrt((R+abs(s))/(2*R)))@V.conj().T
  W=np.vstack([B@Z,Z]) if s>0 else np.vstack([Z,B@Z])
  return W
def calc(q,n,independent):
  s=np.sin(q*.29); n0=160
  ws=[]; us=[]; min_gap=100; wf=[]
  for a in np.arange(n)*2*np.pi/n:
    angles=np.array([a,.31,.37,.13])*q
    D=d0[0]+(1-np.cos(q*.29)-m)*d0[1]
    for mu,(E,F) in enumerate(dirs):
      z=np.exp(1j*angles[mu])
      D+=(z*E+z.conjugate()*F) if mu<3 else ((z-1)*E+(z.conjugate()-1)*F)
    W=make(s,D);ws.append(W)
    if independent:
      HH=np.block([[s*np.eye(n0),D],[D.conj().T,-s*np.eye(n0)]])
      val,V=eigh(HH,driver='evd')
      u=V[:,val<0];us.append(u)
      min_gap=min(min_gap,min(abs(val)))
      wf.append(np.max(abs(W@W.conj().T-u@u.conj().T)))
  def loop(v):
    return np.angle(np.prod([np.linalg.slogdet(a.conj().T@b)[0] for a,b in zip(v,v[1:]+v[:1])]))
  one=loop(ws); two=loop(us) if independent else 0
  # centered derivative integral -iTr W† dW, consistent sign with overlap product.
  integral=sum(np.imag(np.vdot(a,b-c))/2 for a,b,c in zip(ws,ws[1:]+ws[:1],ws[-1:]+ws[:-1]))
  return one,two,integral,min_gap,max(wf) if independent else 0
for n in [32,64,128]:
  R=[]
  for q,mult in [(1,6),(-4,3),(2,3),(-3,2),(6,1)]:
    v=calc(q,n,n==32);R.append((q,mult,*v));print(n,R[-1],flush=True)
  print('total',n,np.angle(np.exp(1j*sum(x[1]*x[2] for x in R))),np.angle(np.exp(1j*sum(x[1]*x[4] for x in R))),flush=True)

```

