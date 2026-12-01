const C=require('../data/toe_20261130_signed_e6_cubic.json');
function run(C){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),ok=(x,m)=>{if(!x)throw Error(m)},dot=(a,b)=>sum(a.map((x,i)=>x*b[i]));
function grad(x){let v=I(27).map(()=>0);for(const {t,sign} of C.triples)for(let i=0;i<3;i++)v[t[i]]+=sign*x[t[(i+1)%3]]*x[t[(i+2)%3]];return v}
function hess(x){let H=I(27).map(()=>I(27).map(()=>0));for(const {t,sign} of C.triples)for(let i=0;i<3;i++){let j=t[(i+1)%3],k=t[(i+2)%3];H[j][k]+=sign*x[t[i]];H[k][j]+=sign*x[t[i]]}return H}
function eig(a){a=a.map(r=>r.slice());let n=a.length;for(let l=0;l<100*n*n;l++){let p=0,q=1,m=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(a[i][j])>m){m=Math.abs(a[i][j]);p=i;q=j}if(m<1e-12)return a.map((r,i)=>r[i]).sort((a,b)=>a-b);let t=.5*Math.atan2(2*a[p][q],a[q][q]-a[p][p]),c=Math.cos(t),s=Math.sin(t),u=a[p][p],v=a[q][q],w=a[p][q];a[p][p]=c*c*u+s*s*v-2*c*s*w;a[q][q]=s*s*u+c*c*v+2*c*s*w;a[p][q]=a[q][p]=0;for(let k=0;k<n;k++)if(k!==p&&k!==q){u=a[k][p];v=a[k][q];a[k][p]=a[p][k]=c*u-s*v;a[k][q]=a[q][k]=s*u+c*v}}throw Error("eig convergence")}
const hist=a=>{let h={};for(let v of a){let k=(Math.abs(v)<1e-9?0:v).toFixed(8);h[k]=(h[k]||0)+1}return h};
let unit=I(27).map(i=>+(i===0)),H=hess(unit),es=eig(H);ok(grad(unit).every(x=>x===0)&&es.filter(x=>Math.abs(x)>1e-9).length===10,"rank one");
let vac=[];for(const {t,sign} of C.triples){let x=I(27).map(i=>t.includes(i)?(i===t[0]?sign:1)/Math.sqrt(3):0),G=grad(x),mu=1/Math.sqrt(3);ok(G.every((v,i)=>Math.abs(v-mu*x[i])<1e-12),"stationarity");let E=eig(hess(x)),real=E.map(v=>mu-v),imag=E.map(v=>mu+v);let j=real.findIndex(v=>Math.abs(v+mu)<1e-9);ok(j>=0,"radial");real.splice(j,1);let total=[...real,...imag];ok(total.filter(v=>Math.abs(v)<1e-9).length===26&&Math.min(...total)>-1e-9,"F4 Hessian");vac.push(hist(total))}
ok(vac.every(v=>JSON.stringify(v)===JSON.stringify(vac[0])),"orbit same");
const rank1mass=hist([...es.map(v=>2*v*v),...es.map(v=>2*v*v)].map((v,i)=>i===0?v:v)); // use separate radial eigenvalue, since radial is zero mode
let m=[...es,...es].map(v=>2*v*v);m.splice(m.indexOf(0),1,8); // numerically exact zero present
// one-loop RG: Roy/Juricic/Herbut eqs 11-14 in neutral scalar-free QED and charged 2D GNY.
function flow(D,NF,NB,g2,initial){let x=initial.slice(),rows=[],s=0;
function beta(x){let [f,b,c,a]=x,u=f/c,v=b/c;let df=4*a*f/(3*(1+u)**2)*(1+2*u+u*u-4*u**3)-4*g2/3*(f-b)/(b*(f+b)**2),db=NB?4*a*f/(15*(1+v)**2)*(23-14*v-21*v*v+12*v**3)-NF/2*g2*b/f**3*(1-(f/b)**2):0,dc=D===3?-2/3*a*c*(NF*(1-u*u)+NB*c*f/b**2*(1/v**2-1)):0,da=D===3?-4/3*a*a*(NF+NB*c**3*f/b**4):0;return [df,db,dc,da]}
function step(h){const F=(s,x)=>beta(x).map(v=>v*Math.exp(s)),a=F(s,x),b=F(s+h/2,x.map((v,i)=>v+h*a[i]/2)),c=F(s+h/2,x.map((v,i)=>v+h*b[i]/2)),d=F(s+h,x.map((v,i)=>v+h*c[i]));x=x.map((v,i)=>v+h*(a[i]+2*b[i]+2*c[i]+d[i])/6);s+=h}
for(const l of [0,1,3,10,30,40,100,300,1000,10000]){if(D===2&&l>100)break;let end=Math.log1p(l);while(s<end-1e-12){let h=Math.min(.001,end-s, D===2?.01/Math.exp(s):1);step(h)}rows.push({l,vF:x[0],vB:NB?x[1]:null,c:x[2],alpha:x[3],spread:NB?Math.max(...x.slice(0,3))-Math.min(...x.slice(0,3)):Math.abs(x[0]-x[2])})}return rows}
const rg=[];for(const NF of [1,3,12])rg.push({D:3,NF,NB:0,asymptotic_exponent:1+2/NF,rows:flow(3,NF,0,0,[.7,1,1,.03])});for(const v of [[.7,.4,1,.03],[.4,.7,1,.03]])rg.push({D:2,NF:1,NB:1,rows:flow(2,1,1,.03,v)});
// Two coupled acoustic fields: finite-size lattice spectral poles, exact quadratic hostile control.
const waves=[];for(const L of [16,32,64,128,256,512]){let k=2*Math.PI/L,d=4*Math.sin(k/2)**2;for(const mass of [0,.2]){let a=d+mass,b=4*d+mass,c=.4*d-mass,ev=[(a+b-Math.hypot(a-b,2*c))/2,(a+b+Math.hypot(a-b,2*c))/2];waves.push({L,mass,omega:ev.map(Math.sqrt),phase_velocity:ev.map(x=>Math.sqrt(x)/k)})}}
return {vacuum:{rank1_index:0,rank1_holomorphic_hessian:hist(es),rank1_real_mass_spectrum:hist(m),rank3_support_count:vac.length,rank3_tangent_hessian:vac[0],rank3_value:1/(3*Math.sqrt(3))},rg,waves}
}
console.log(JSON.stringify(run(C),null,2));
