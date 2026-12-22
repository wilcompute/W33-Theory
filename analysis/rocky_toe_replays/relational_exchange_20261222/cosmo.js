function run(N=170,M=240){
const a=11/108,b=198/481,z0=1-a*b,L0=2.435e18/(100*Math.sqrt(Math.PI**2*114.25/90)),Dt=58/N,D0=1/(1+(.35/.65)**2);
const norm=1.5*3*.35**2/(16*Math.PI**2)*.01*(4e-6)**2;
function calc(tc,w,Te){
let rows=[],W=1,V=0;
for(let i=0;i<N;i++){
 let T=100+Dt*(i+.5),sph=Math.exp(.83*(T-131.7))*(131.7/T)**2,g=sph/z0,v=Te/(T*T*z0);
 let d=Math.sqrt((g-v)**2+4*g*v*a*b),L=(g+v+d)/2,l=g*v*z0/L;
 let f=Math.exp(-l*Dt),j=Math.exp(-L*Dt),m=(f-j)/d;
 let Wn=f*W+m*((l-g)*W+v*a*V),Vn=f*V+m*(g*b*W+(l-v)*V);
 let P=(2/3)*D0*(V-Vn),Q=W-Wn+(2/3)*(1-D0)*(V-Vn);
 rows.push({T,K:P+.5*(1+Math.tanh((T-tc)/w))*Q});
 W=Wn;V=Vn;
}
rows.reverse();
let best={pos:0,neg:0,posFeasible:0,negFeasible:0,posCell:0,negCell:0};
let amin=L0*(1/100-1e-6),kmin=1e-9,kmax=2e-6;
let tv=rows.reduce((a,r)=>a+Math.abs(r.K),0);
for(let qi=0;qi<M;qi++){
let ratio=(kmax/kmin)**(1/M),k=kmin*ratio**qi,hi=k*ratio,s=T=>L0*(1/T-1e-6)*k*k;
let upper=ratio**4,lower=Math.exp(-2*(hi*hi-k*k)*amin)/ratio;
let P=[],A=[],B=[],C=[];
for(let i=0;i<=N;i++){P.push(s(158-Dt*i));}
function build(sgn){
let a=[0],b=[0],c=[0];
for(let i=0;i<N;i++){let h=rows[i],x=s(h.T),u=-Math.expm1(-x),v=Math.exp(-x),K=Math.max(0,sgn*h.K)*norm/k;a.push(a[i]+K*u*u);b.push(b[i]+K*u*v);c.push(c[i]+K*v*v);}
return {a,b,c};
}
let plus=build(1),minus=build(-1);
function mixed(Z,i,j){let x=Math.expm1(P[i]),y=Math.expm1(P[j]);return Z.a[i]+x*(Z.b[j]-Z.b[i])+x*y*(Z.c[N]-Z.c[j]);}
let pi=0,ni=0,pf=0,nf=0;
for(let i=0;i<=N;i++){
let y=mixed(plus,i,i)-mixed(minus,i,i);
pf=Math.max(pf,y);nf=Math.max(nf,-y);
for(let j=i;j<=N;j++){
 let p=mixed(plus,i,j),m=mixed(minus,i,j);
 if(p-m>best.pos){best.pos=p-m;best.posAt=[k,158-Dt*i,158-Dt*j];}
 if(m-p>best.neg){best.neg=m-p;best.negAt=[k,158-Dt*i,158-Dt*j];}
 let ii=Math.min(N,i+1),jj=Math.min(N,j+1);
 pi=Math.max(pi,upper*mixed(plus,ii,jj)-lower*m);ni=Math.max(ni,upper*mixed(minus,ii,jj)-lower*p);
}}
best.posCell=Math.max(best.posCell,pi);best.negCell=Math.max(best.negCell,ni);
best.posFeasible=Math.max(best.posFeasible,pf);best.negFeasible=Math.max(best.negFeasible,nf);
}
return {tc,w,Te,best, lowTail:norm*tv*amin**2*kmin**3,highTail:norm*tv/kmax,finalCap:Math.max(best.posCell,best.negCell,norm*tv/kmax,norm*tv*amin**2*kmin**3)};
}
return [[160,10,85000],[150,10,85000],[145,10,85000],[140,5,85000],[160,10,21250]].map(x=>calc(...x));
}
console.log(JSON.stringify(run(),null,2));