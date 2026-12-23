"""Autonomous reversible two-state collision gate, prior exact quadrature weights."""
import numpy as np,json,itertools
from fractions import Fraction
from scipy.linalg import solve
WTS=[{"R":9,"t":8,"weights":[[[0,0,9],"1693/17920"],[[1,4,8],"6561/12544"],[[3,6,6],"12123/39200"],[[4,4,7],"6561/89600"]],"gap":0.07839322500949641},{"R":27,"t":10,"weights":[[[0,0,27],"6300979949248604177092502846617987/85883211187305797488030554423600000"],[[2,7,26],"6700956/91334939"],[[2,10,25],"16196474484853658367570232407647910093/220760143640574882510961304634924800000"],[[2,14,23],"200013492705174540802772016248503491/1009189228071199462907251678331084800"],[[3,12,24],"7569932/65265365"],[[7,14,22],"6700956/91334939"],[[9,18,18],"477997215240573849020867688199042583/2000735287819475858281159795852185600"],[[10,10,23],"453048237338567425783060030885787823/6175108913023073636670246283494400000"],[[12,12,21],"3756642/46913581"]],"gap":0.06755821785132993},{"R":45,"t":14,"weights":[[[0,0,45],"132211385455114318991705874147651871967339/2767016204007377756070331724176467640320000"],[[0,27,36],"1496547/31320826"],[[4,28,35],"1496547/31320826"],[[5,8,44],"2021938685679194251845360659789417035067802801/42316605998224403029208292333021532956078899200"],[[5,20,40],"13768860573694278855581556435616195413725873462599/108853900955958826213292383567180390696229273600000"],[[6,15,42],"8185557/51492439"],[[6,30,33],"7080627337341248618358827418324280165116280199/83098290461914996796754453526731458968996454400"],[[8,19,40],"1496547/31320826"],[[13,16,40],"128837427714471180845875127715052502413234519/2177078019119176524265847671343607813924585472"],[[15,30,30],"110454932620718153697981656909575963368983509/889768648101122409686366045055495375590400000"],[[16,20,37],"441145322801928228204878700845548420285627/9232610734037950446088006853002147026534400"],[[20,20,35],"300929/3231778"],[[20,28,29],"68295843393920995861821539635689931348478517/1031414513431096749834403051292525567821414400"]],"gap":0.06377357542785585},{"R":63,"t":18,"weights":[[[0,0,63],"334920107243463285916698848156019582291880212709444764904480293973649441461225289905583/13005450024377132066091005364726728964840109481703186596035578794042172027613265584128000"],[[2,11,62],"87727784978100800384688064371521923168638881647561277697939648720641647973005886808373224462071/3406601450933697661998010876930944202699587466153639992118807389782456077299113266669289472000000"],[[2,22,59],"87470783273230631521754894034670158382294392804851226097604720913305849339775458229303672793/907125474836489471639302378908020752019358129159733300998507338144117845502303029002240000000"],[[2,34,53],"13712555899396207745682408262628780663648616653622326558992919800739684087119047907603758102406747/378598528501621836346535692133319005548036028333020991492949492182420655140849782045336535040000000"],[[2,43,46],"509718017419898165922677671063620737638146508276583571793793031085112716125871730914069489189619/19793115010742265675380922186821449600761586635013716734467030715369393741722051171617275904000000"],[[5,10,62],"2503965/97232716"],[[5,38,50],"2417963/55795288"],[[7,28,56],"2503965/97232716"],[[10,37,50],"7336667/52914989"],[[11,22,58],"1326887/27811834"],[[12,15,60],"227738157905205657298508061671058988755513091837430094805102647065321225048402136330738954990545273/2886273416470550550975912778846876225632219791889755202900427213615751676877551284315862735716352000"],[[12,24,57],"3673104107594222926158679244792621833906330985445779843331612833632397064306830398980065263/142632140837525668099520897577714086479279075249645124327588830285836882413391529207234560000"],[[12,39,48],"1255503272798068172075644805767998314891719902879843490075168636954528583499079551674772559/48753074887644935242423516107454038955757735038763806701168127605982856614218346401792000000"],[[18,27,54],"5881243/61221410"],[[21,42,42],"57570911493011540355854546691012926225976857465698899025584508396167690043169642853854067721849/2235564829005678605737293164320658530249440320836879112055830259182528522593952034286829568000000"],[[22,26,53],"425577439719058237797969603536414604779054353223847727192429682345119948589601425920254311017/15781282144115701453258434189886187326073746510022059983376017240020869019396145251450880000000"],[[22,37,46],"7903699/97307970"],[[24,33,48],"1837434/33828983"],[[26,38,43],"2503965/97232716"],[[28,28,49],"370086718503968156190867924463778976052523519368785586748464022161014311901455380080578210399/14371022276936730933030560928023035506148320977282021188619314567416600090512658470461440000000"],[[34,37,38],"21280470372029813109829382553347437701361747649966971434803402762231745310540257716836972403/498832946124505975106394363202171563444421225484802107456105173802970306691778781413376000000"]],"gap":0.058410254261635965}]
def build(d):
 R=d['R'];p=[];w=[]
 for o,a in d['weights']:
  v=sorted({tuple(x*y for x,y in zip(q,s)) for q in itertools.permutations(o) for s in itertools.product([-1,1],repeat=3)})
  p+=v;w += [float(Fraction(a))/len(v)]*len(v)
 n=len(p); P=np.array(p); W=np.array(w);V=P/R
 assert abs(W.sum()-1)<1e-12
 groups={}
 for i,v in enumerate(p):
  for j in range(i):
   key=tuple(x+y for x,y in zip(v,p[j]));groups.setdefault(key,[]).append((i,j))
 H=np.zeros((n,n));nr=0
 for g in groups.values():
  m=len(g)
  if m<2: continue
  nr+=m*(m-1)//2
  ids=np.asarray(g).ravel();H[np.ix_(ids,ids)]-=1
  for i,j in g:H[np.ix_([i,j],[i,j])]+=m
 C=H/np.sqrt(W[:,None]*W[None,:]);sc=np.trace(C)/(n-4); C/=sc
 eig=np.linalg.eigvalsh(C); delta=eig[4]
 assert np.max(np.abs(eig[:4]))<1e-8 and abs(delta-d['gap'])<1e-9
 F=np.sqrt(W)[:,None]*np.column_stack((np.ones(n),np.sqrt(3)*V))
 assert np.max(np.abs(F.T@F-np.eye(4)))<1e-11
 assert np.max(np.abs(C@F))<1e-10
 return V,W,C,F,delta,2*nr/sc,nr
def frame(n):
 n=np.array(n);n=n/np.linalg.norm(n)
 e=np.cross([0,1,0],n);e=e/np.linalg.norm(e);f=np.cross(n,e)
 return n,e,f
def response(V,W,C,F,delta,rho,xi,k,z,fr):
 # Desired static relaxation c=1. Choose rates to remove occupancy rescaling exactly.
 gam=1-rho;b=(1-rho)**2/rho;nu=(1/xi-1)/(rho*delta)
 n,e,f=fr;Z=z+1j*k*(V@n)
 U=np.sqrt(W)[:,None]*np.column_stack((np.ones(len(V)),V@e,(V@e)*(V@f),((V@e)**2-(V@f)**2)/2))
 U=U/np.linalg.norm(U,axis=0)
 D=Z+gam; g=np.sqrt(gam*b)
 X1=solve(nu*C+np.diag(Z+b-g*g/D),np.sqrt(rho)*U+g*np.sqrt(1-rho)*U/D[:,None],assume_a='gen',check_finite=False)
 X0=(np.sqrt(1-rho)*U+g*X1)/D[:,None]
 X=np.sqrt(1-rho)*X0+np.sqrt(rho)*X1
 # BGK exact compare via Woodbury.
 d=1/(Z+1);K=F.T@(d[:,None]*F);Y=d[:,None]*U
 Y+=d[:,None]*F@np.linalg.solve(np.eye(4)-K,F.T@Y)
 err=np.max(np.abs(U.T@(X-Y)))
 Znorm=np.max(np.abs(Z));s=gam+b
 bound=(xi+rho/(1-rho)*Znorm/(1-Znorm/s))/(z.real**2)
 assert err<=bound+1e-7
 # exact static Schur error in nonconserved spectral sector
 stat=1/(1+rho*nu*delta)
 assert abs(stat-xi)<1e-12
 return U.T@X,err,bound
# Exact detailed balance of native pair reactions in active species and velocity-preserving activation.
def micro_checks(d):
 from math import factorial
 R=d['R'];p=[];w=[]
 for o,a in d['weights']:
  v=sorted({tuple(x*y for x,y in zip(q,s)) for q in itertools.permutations(o) for s in itertools.product([-1,1],repeat=3)})
  p+=v;w += [Fraction(a)/len(v)]*len(v)
 groups={}
 for i,v in enumerate(p):
  for j in range(i):
   key=tuple(x+y for x,y in zip(v,p[j]));groups.setdefault(key,[]).append((i,j))
 checks=0;rho=Fraction(1,20);g=Fraction(19,20);b=g*(1-rho)/rho;nu=Fraction(7)
 for group in groups.values():
  for (i,j),(k,l) in itertools.combinations(group,2):
   ids=(i,j,k,l);assert len(set(ids))==4
   x=(1+(i%3),2+(j%2),1+(k%4),1+(l%3));y=(x[0]-1,x[1]-1,x[2]+1,x[3]+1)
   def pm(n):return np.prod([((rho*w[q])**m)/factorial(m) for q,m in zip(ids,n)])
   f=nu/rho*x[0]*x[1]/(w[i]*w[j]);r=nu/rho*y[2]*y[3]/(w[k]*w[l]);assert pm(x)*f==pm(y)*r;checks+=1
 for wi in w:
  for n0 in range(1,5):
   for n1 in range(4):
    p=lambda a,c:((1-rho)*wi)**a/factorial(a)*(rho*wi)**c/factorial(c)
    assert p(n0,n1)*g*n0==p(n0-1,n1+1)*b*(n1+1);checks+=1
 return checks
rng=np.random.default_rng(3917); gate_tests=0; max_ratio=0
for n in range(2,11):
 for _ in range(20):
  r=np.sqrt(rng.uniform(.1,1,n));r/=np.linalg.norm(r)
  conductance=rng.uniform(.2,2,(n,n));conductance=(conductance+conductance.T)/2;np.fill_diagonal(conductance,0)
  K=(np.diag(conductance.sum(axis=1))-conductance)/(r[:,None]*r[None,:])
  v=rng.uniform(.1,5,n);v[:rng.integers(1,n)]=0
  iz=np.flatnonzero(v==0);c=1/(r[iz]@solve(K[np.ix_(iz,iz)],r[iz],assume_a='pos'))
  A=(r*r)@v
  for lam in [.01,.1,1,10,100]:
   f=1/(r@solve(K+lam*np.diag(v),r,assume_a='pos')); bound=c*lam*A/(c+lam*A);assert f<=bound*(1+1e-9);max_ratio=max(max_ratio,f/bound);gate_tests+=1
rows=[]
for d in WTS:
 V,W,C,F,delta,A0,nr=build(d);out=[]
 for rho,xi in [(0.05,.1),(.01,.01),(.001,.001)]:
  E=[];rot=[];B=[]
  for k in [.5,1.]:
   for z in [.2+.3j,.2+1.1j]:
    a,ea,ba=response(V,W,C,F,delta,rho,xi,k,z,frame([0,0,1]));b,eb,bb=response(V,W,C,F,delta,rho,xi,k,z,frame([1,2,3]))
    E.extend([ea,eb]); B.extend([ba,bb]); rot.append(float(np.max(np.abs(a-b))))
  out.append(dict(rho=rho,xi=xi,mean_active_rate=(1/xi-1)/delta,stationary_events_per_unit=A0*(1/xi-1)/delta, max_response_error=max(E),max_rotation_difference=max(rot), max_bound=max(B)))
 rows.append(dict(R=d['R'],D=d['t'],N=len(W),reactions=nr,delta=delta,base_bidirectional_activity=A0,results=out))
print(json.dumps(dict(shells=rows,exact_microscopic_balance_checks=micro_checks(WTS[0]),general_gate_cases=gate_tests,max_f_to_upper=max_ratio),indent=2))
