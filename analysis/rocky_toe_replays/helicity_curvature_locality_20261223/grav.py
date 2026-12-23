"""Reciprocal radiation-stress tensor pole, Ward and phase-space constraint controls."""
import numpy as np,json,math,itertools
from fractions import Fraction as F
WTS=[{"R":9,"t":8,"weights":[[[0,0,9],"1693/17920"],[[1,4,8],"6561/12544"],[[3,6,6],"12123/39200"],[[4,4,7],"6561/89600"]],"gap":0.07839322500949641},{"R":27,"t":10,"weights":[[[0,0,27],"6300979949248604177092502846617987/85883211187305797488030554423600000"],[[2,7,26],"6700956/91334939"],[[2,10,25],"16196474484853658367570232407647910093/220760143640574882510961304634924800000"],[[2,14,23],"200013492705174540802772016248503491/1009189228071199462907251678331084800"],[[3,12,24],"7569932/65265365"],[[7,14,22],"6700956/91334939"],[[9,18,18],"477997215240573849020867688199042583/2000735287819475858281159795852185600"],[[10,10,23],"453048237338567425783060030885787823/6175108913023073636670246283494400000"],[[12,12,21],"3756642/46913581"]],"gap":0.06755821785132993},{"R":45,"t":14,"weights":[[[0,0,45],"132211385455114318991705874147651871967339/2767016204007377756070331724176467640320000"],[[0,27,36],"1496547/31320826"],[[4,28,35],"1496547/31320826"],[[5,8,44],"2021938685679194251845360659789417035067802801/42316605998224403029208292333021532956078899200"],[[5,20,40],"13768860573694278855581556435616195413725873462599/108853900955958826213292383567180390696229273600000"],[[6,15,42],"8185557/51492439"],[[6,30,33],"7080627337341248618358827418324280165116280199/83098290461914996796754453526731458968996454400"],[[8,19,40],"1496547/31320826"],[[13,16,40],"128837427714471180845875127715052502413234519/2177078019119176524265847671343607813924585472"],[[15,30,30],"110454932620718153697981656909575963368983509/889768648101122409686366045055495375590400000"],[[16,20,37],"441145322801928228204878700845548420285627/9232610734037950446088006853002147026534400"],[[20,20,35],"300929/3231778"],[[20,28,29],"68295843393920995861821539635689931348478517/1031414513431096749834403051292525567821414400"]],"gap":0.06377357542785585},{"R":63,"t":18,"weights":[[[0,0,63],"334920107243463285916698848156019582291880212709444764904480293973649441461225289905583/13005450024377132066091005364726728964840109481703186596035578794042172027613265584128000"],[[2,11,62],"87727784978100800384688064371521923168638881647561277697939648720641647973005886808373224462071/3406601450933697661998010876930944202699587466153639992118807389782456077299113266669289472000000"],[[2,22,59],"87470783273230631521754894034670158382294392804851226097604720913305849339775458229303672793/907125474836489471639302378908020752019358129159733300998507338144117845502303029002240000000"],[[2,34,53],"13712555899396207745682408262628780663648616653622326558992919800739684087119047907603758102406747/378598528501621836346535692133319005548036028333020991492949492182420655140849782045336535040000000"],[[2,43,46],"509718017419898165922677671063620737638146508276583571793793031085112716125871730914069489189619/19793115010742265675380922186821449600761586635013716734467030715369393741722051171617275904000000"],[[5,10,62],"2503965/97232716"],[[5,38,50],"2417963/55795288"],[[7,28,56],"2503965/97232716"],[[10,37,50],"7336667/52914989"],[[11,22,58],"1326887/27811834"],[[12,15,60],"227738157905205657298508061671058988755513091837430094805102647065321225048402136330738954990545273/2886273416470550550975912778846876225632219791889755202900427213615751676877551284315862735716352000"],[[12,24,57],"3673104107594222926158679244792621833906330985445779843331612833632397064306830398980065263/142632140837525668099520897577714086479279075249645124327588830285836882413391529207234560000"],[[12,39,48],"1255503272798068172075644805767998314891719902879843490075168636954528583499079551674772559/48753074887644935242423516107454038955757735038763806701168127605982856614218346401792000000"],[[18,27,54],"5881243/61221410"],[[21,42,42],"57570911493011540355854546691012926225976857465698899025584508396167690043169642853854067721849/2235564829005678605737293164320658530249440320836879112055830259182528522593952034286829568000000"],[[22,26,53],"425577439719058237797969603536414604779054353223847727192429682345119948589601425920254311017/15781282144115701453258434189886187326073746510022059983376017240020869019396145251450880000000"],[[22,37,46],"7903699/97307970"],[[24,33,48],"1837434/33828983"],[[26,38,43],"2503965/97232716"],[[28,28,49],"370086718503968156190867924463778976052523519368785586748464022161014311901455380080578210399/14371022276936730933030560928023035506148320977282021188619314567416600090512658470461440000000"],[[34,37,38],"21280470372029813109829382553347437701361747649966971434803402762231745310540257716836972403/498832946124505975106394363202171563444421225484802107456105173802970306691778781413376000000"]],"gap":0.058410254261635965}]
def shell(d):
 P={};R=d["R"]
 for o,a in d["weights"]:
  pp={tuple(x*y for x,y in zip(p,s)) for p in itertools.permutations(o) for s in itertools.product([-1,1],repeat=3)}
  for p in pp:P[p]=F(a)/len(pp)
 v=np.array(sorted(P),dtype=float)/R;w=np.array([float(P[tuple(int(q) for q in p)]) for p in sorted(P)])
 return v,w,P
def tensor(d):
 V,w,P=shell(d);R=d['R'];u2=15*w*V[:,0]**2*V[:,1]**2
 assert abs(u2.sum()-1)<1e-12
 # axial cross stress lies in odd-x odd-y sector. Aggregate identical streaming mu.
 groups={}
 for mu,a in zip(V[:,2],u2):
  i=int(round(R*mu))
  if a>0:groups[i]=groups.get(i,0)+a
 mu=np.array(sorted(groups))/R;u=np.sqrt(np.array([groups[i] for i in sorted(groups)]))
 g=.5;gam=.8;c=1.;rows=[]
 chi1=float(np.sum(u*u/(1-mu)));ccrit=math.sqrt(1-g*g*chi1)
 def principal(c):
  X=np.zeros((len(mu)+2,len(mu)+2));X[0,1]=X[1,0]=c;X[1,2:]=X[2:,1]=g*u;X[2:,2:]=np.diag(mu);return np.linalg.eigvalsh(X)
 fmax=float(principal(1)[-1]);critmax=float(principal(ccrit)[-1]);assert fmax>1 and abs(critmax-1)<1e-11
 def A(k,gamma,der):
  gg=g*k if der else g;m=len(mu)+2
  A=np.zeros((m,m),complex);A[0,1]=c*k;A[1,0]=-c*k;A[1,2:]=-gg*u;A[2:,1]=gg*u;A[2:,2:]=np.diag(-gamma-1j*k*mu)
  assert np.max(np.abs(A+A.conj().T-np.diag([0,0]+[-2*gamma]*len(mu))))<1e-14
  return A
 for k in [.001,.003,.01,.03,.1]:
  X=A(k,gam,False);lam=np.linalg.eigvals(X);idx=np.argmin(abs(lam));z=lam[idx]
  assert max(lam.real)<=1e-10
  # derivative coupling near ±i c k
  L=np.linalg.eigvals(A(k,gam,True));b=L[np.argmin(abs(L-1j*c*k))]
  # coherent collisionless band residue
  H=1j*A(k,0,False);e,Q=np.linalg.eigh(H);ac=(abs(e)>=.1*k)&(abs(e)<=2*k);weight=float(np.sum(np.abs(Q[0,ac])**2));bound=2*c*c*max(c,1)**2*k*k/(.1**2*(g-2*k)**2)
  assert weight<=bound+1e-10
  high=abs(e)>g/2;pi_low=float(np.sum(np.abs(Q[1,~high])**2));q_low=float(np.sum(np.abs(Q[0,~high])**2))
  rows.append(dict(k=k,non_derivative_diff_re_over_k2=float(z.real/k**2),non_derivative_im=float(z.imag),derivative_phase_speed=float(b.imag/k),derivative_damping_over_k2=float(b.real/k**2),collisionless_acoustic_q_weight=weight,analytic_weight_bound=bound,collisionless_total_low_pi_weight=pi_low,collisionless_total_low_q_weight=q_low,high_abs_frequency_min=float(np.min(abs(e[high])))))
 return dict(R=R,active_mu=len(mu),kinetic_weights=u2.sum(),chi_front=chi1,crit_bare_speed=ccrit,front_at_bare1=fmax,front_at_crit=critmax,rows=rows)
# Exact rational Ward metric from cross-label velocity exchange
ward=[]
for d in WTS:
 _,_,P=shell(d);R=d['R'];n=F(0);mean=[sum(w*p[i] for p,w in P.items()) for i in range(3)]
 # sum unordered p,q equilibrium exchange weight times squared momentum difference/R²
 # identity = mean squared radius minus squared mean. Explicit pair census on R9,27 only.
 expr=sum(w*sum(x*x for x in p) for p,w in P.items())/R**2-sum(x*x for x in mean)/R**2
 assert expr==1
 if R<=27:
  n=sum(P[p]*P[q]*sum((x-y)**2 for x,y in zip(p,q))/R**2 for p,q in itertools.combinations(P,2));assert n==1
 ward.append(dict(R=R,pair_exchange_kappa=str(expr),explicit_pair_check=R<=27))
# Continuous H-H matter bracket analytic cancellation validated random curved inverse metrics and gradients.
rng=np.random.default_rng(8041);res=0.
for _ in range(1000):
 A=rng.normal(size=(3,3));g=A.T@A+np.eye(3);p=rng.normal(size=3);N,M=rng.normal(size=2);dN,dM=rng.normal(size=(2,3));dg=rng.normal(size=(3,3,3));dg=(dg+dg.transpose(0,2,1))/2
 E=np.sqrt(p@g@p);dE=np.einsum('i,kij,j->k',p,dg,p)/(2*E);dpE=g@p/E
 lhs=(E*dN+N*dE)@(M*dpE)-(N*dpE)@(E*dM+M*dE);rhs=(M*dN-N*dM)@g@p;res=max(res,abs(lhs-rhs))
assert res<1e-10
# Fixed finite algebra: Leibniz applied to idempotents forces all derivations zero.
# Finite Hermitian operator trace commutator norm obstruction numerical samples.
traceResidual=0.;minError=1e100
for n in range(2,25):
 X=rng.normal(size=(n,n));Y=rng.normal(size=(n,n));X=(X+X.T)/2;Y=(Y+Y.T)/2
 Q=X@Y-Y@X-1j*np.eye(n);traceResidual=max(traceResidual,abs(np.trace(Q)+1j*n));minError=min(minError,np.linalg.norm(Q,2))
assert minError>=1-1e-10

# Exact matched-metric linear ADM constraints (native variables) numerical identities
from fractions import Fraction
# Symbolic/ rational TT axis frame projector eigenvalues via explicit basis
E=[]
for i,j in [(0,1),(0,2),(1,2)]:
 M=np.zeros((3,3));M[i,j]=M[j,i]=1/np.sqrt(2);E.append(M)
E.append(np.diag([1,-1,0])/np.sqrt(2));E.append(np.diag([1,1,-2])/np.sqrt(6))
def TT(p,h):
 n=p/np.linalg.norm(p);P=np.eye(3)-np.outer(n,n);return P@h@P-.5*P*np.trace(P@h)
sump=np.zeros((5,5))
for p in np.eye(3):
 sump+=np.array([[np.sum(a*TT(p,b)) for b in E] for a in E])
assert np.max(np.abs(np.linalg.eigvalsh(sump)-[1,1,1,1.5,1.5]))<1e-12
rr=0.;coneerr=0.;counts=0
for _ in range(500):
 k=rng.uniform(-np.pi,np.pi,3);p=2*np.sin(k/2);G=np.diag(1-p*p/4+np.dot(p,p)/12);S=np.diag(np.sqrt(np.diag(G)));Sinv=np.diag(1/np.sqrt(np.diag(G)));q=S@p;w=q@q;A=G@p
 h=rng.normal(size=(3,3));h=(h+h.T)/2;pi=rng.normal(size=(3,3));pi=(pi+pi.T)/2
 hp0=S@h@S;pp0=Sinv@pi@Sinv
 Vprim=(w*np.trace(hp0@hp0)-2*(hp0@q)@(hp0@q)+2*(q@hp0@q)*np.trace(hp0)-w*np.trace(hp0)**2)/2
 Vlocal=(w*np.trace(G@h@G@h)-2*A@h@G@h@A+2*(A@h@A)*np.trace(G@h)-w*np.trace(G@h)**2)/2
 Cmat=np.outer(A,A)-w*G
 grad=w*hp0-np.outer(q,hp0@q)-np.outer(hp0@q,q)+np.trace(hp0)*np.outer(q,q)+(q@hp0@q-w*np.trace(hp0))*np.eye(3)
 Hdot=Sinv@(pp0-.5*np.trace(pp0)*np.eye(3))@Sinv
 # C-H and momentum-H brackets
 rr=max(rr,abs(Vprim-Vlocal),np.linalg.norm(Cmat@p),np.linalg.norm(S@grad@S@p),abs(np.sum(Cmat*Hdot)-p@pi@p))
 Q=TT(q,hp0);Vtt=(w*np.trace(Q@Q)-2*(Q@q)@(Q@q)+2*(q@Q@q)*np.trace(Q)-w*np.trace(Q)**2)/2
 rr=max(rr,abs(Vtt-w*np.trace(Q@Q)/2))
 Ef2=np.sum(np.sin(k)**2)+(np.sum(1-np.cos(k)))**2/3
 coneerr=max(coneerr,abs(Ef2-w));counts+=1
assert rr<1e-10 and coneerr<1e-10
ADM=dict(checks=counts,bracket_potential_residual=rr,shared_dispersion_residual=coneerr,TT_axis_sum_eigenvalues=np.linalg.eigvalsh(sump).tolist())

print(json.dumps(dict(ADM=ADM,tensor=[tensor(d) for d in WTS],ward=ward,Vlasov_bracket_checks=1000,Vlasov_residual=res,finite_trace_checks=23,min_sample_commutator_error=minError,trace_residual=traceResidual),indent=2))
