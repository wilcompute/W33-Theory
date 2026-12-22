// node gauge.js. Numeric sparse resolvents and local Jacobi diagonalization.
const solve=function run(){
const mod=x=>(x%3+3)%3,pop=x=>{let s=0;for(;x;x&=x-1)s++;return s},A=(x,m)=>{if(!x)throw Error(m)},links=[[0,2],[2,1],[0,3],[3,1],[0,4],[4,1]],cyc=[[1,1,2,2,0,0],[1,1,0,0,2,2]],U=.6,lam=.28,M=30,D=20;
let E=Array.from({length:729},(_,e)=>links.map((_,j)=>Math.floor(e/3**j)%3)),en=e=>e.reduce((s,v,i)=>s+v*3**i,0),div=e=>Array.from({length:5},(_,i)=>mod(links.reduce((s,[a,b],j)=>s+(+(a===i)-+(b===i))*e[j],0)));
let dv=E.map(div),checks=0; const bit=(m,x)=>(m>>x)&1,sgn=(m,x)=>1-2*(pop(m&((1<<x)-1))%2);
function cell(N,p=0,out=0){
 let B=[],idx=new Map(); for(let m=0;m<32;m++)if(pop(m)===N)for(let e=0;e<729;e++)if(dv[e].every((v,i)=>v===mod(bit(m,i)-+(i===0)-out*+(i===p))))for(let g=0;g<2;g++){idx.set([m,e,g].join(),B.length);B.push([m,e,g])}
 const id=(m,e,g)=>idx.get([m,e,g].join()),R=B.map(([m,e,g],i)=>{let v=[[i,U/2*E[e].filter(Boolean).length],[id(m,e,1-g),-lam]];
 for(let j=0;j<6;j++){let [a,b]=links[j]; if(bit(m,a)===bit(m,b))continue;if(bit(m,b))[a,b]=[b,a];let ep=E[e].slice();ep[j]=mod(ep[j]+(links[j][0]===a?-1:1));let z=m^(1<<a)^(1<<b),coef=-((j>>1)===g+1?1.5:.7)*sgn(m,a)*sgn(m^(1<<a),b);v.push([id(z,en(ep),g),coef])}
 for(let c of cyc)for(let s of [-1,1])v.push([id(m,en(E[e].map((z,j)=>mod(z+s*c[j]))),g),-.085]);A(v.every(x=>x[0]!==undefined),'Gauss');checks+=v.length;return v});
 return {N,B,id,R,n:B.length}
}
const dot=(x,y)=>x.reduce((s,a,i)=>s+a*y[i],0),mv=(c,x)=>c.R.map(r=>r.reduce((s,[j,a])=>s+a*x[j],0)),norm=x=>Math.sqrt(dot(x,x));
function ground(c){let x=c.B.map((_,i)=>Math.sin(.71*i+.5));x=x.map(a=>a/norm(x));let e=0,res=0,it=0;
 for(;it<20000;it++){let y=mv(c,x);e=dot(x,y);res=norm(y.map((v,i)=>v-e*x[i]));if(res<1e-11)break;let z=x.map((a,i)=>20*a-y[i]);let n=norm(z);x=z.map(a=>a/n)}
 A(res<1e-8,'ground residual '+res);if(x.find(v=>Math.abs(v)>1e-6)<0)x=x.map(v=>-v)
 let rx=new Float64Array(c.n);for(let i=0;i<c.n;i++){let [m,e,g]=c.B[i],z=(m&7)|(bit(m,3)<<4)|(bit(m,4)<<3),ep=E[e].slice();[ep[2],ep[4]]=[ep[4],ep[2]];[ep[3],ep[5]]=[ep[5],ep[3]];rx[c.id(z,en(ep),1-g)]=x[i]*(bit(m,3)&&bit(m,4)?-1:1)}
 return {e,x,parity:dot(x,rx),it,res}
}
function spectrum(c){let H=Array.from({length:c.n},()=>new Float64Array(c.n));for(let i=0;i<c.n;i++)for(let [j,v] of c.R[i])H[i][j]+=v;for(let i=0;i<c.n;i++)for(let j=0;j<c.n;j++)A(Math.abs(H[i][j]-H[j][i])<1e-14,'Hermitian');let max=0;for(let it=0;it<80;it++){max=0;for(let p=0;p<c.n;p++)for(let q=p+1;q<c.n;q++){let d=H[p][q];max=Math.max(max,Math.abs(d));if(Math.abs(d)<1e-15)continue;let a=(H[q][q]-H[p][p])/(2*d),t=(a>=0?1:-1)/(Math.abs(a)+Math.hypot(1,a)),co=1/Math.hypot(1,t),si=t*co;H[p][p]-=t*d;H[q][q]+=t*d;H[p][q]=H[q][p]=0;for(let k=0;k<c.n;k++)if(k!==p&&k!==q){let x=H[k][p],y=H[k][q];H[k][p]=H[p][k]=co*x-si*y;H[k][q]=H[q][k]=si*x+co*y}}
if(max<1e-13)break}let ds=H.map((r,i)=>r[i]).sort((a,b)=>a-b);return {low:ds.slice(0,5),max}} 
let c1=cell(1),c4=cell(4),g1=ground(c1),g4=ground(c4),base=g1.e+g4.e,s1=spectrum(c1),s4=spectrum(c4);A(Math.abs(s1.low[0]-g1.e)<1e-10&&Math.abs(s4.low[0]-g4.e)<1e-10,'ground min'); 
function pair(a,b,x,y){return Float64Array.from({length:a.n*b.n},(_,i)=>x[Math.floor(i/b.n)]*y[i%b.n])}
function hop(a,b,c,d,v,p,q){let out=new Float64Array(c.n*d.n);for(let i=0;i<a.n;i++){let [m,e,g]=a.B[i];if(!bit(m,p))continue;let k=c.id(m^(1<<p),e,g);for(let j=0;j<b.n;j++){let [n,f,h]=b.B[j];if(bit(n,q))continue;let l=d.id(n^(1<<q),f,h);A(k!==undefined&&l!==undefined,'bridge');out[k*d.n+l]+=-sgn(m,p)*sgn(n,q)*(1-2*((a.N-1)%2))*v[i*b.n+j]}}return out}
function inverse(a,b,v){let L=a.n*b.n,w=new Float64Array(L),r=v.slice(),p=r.slice(),rr=dot(r,r),it=0;
 const mat=x=>{let y=new Float64Array(L);for(let i=0;i<a.n;i++)for(let j=0;j<b.n;j++){let k=i*b.n+j,z=(M+D-base)*x[k];for(let [l,g] of a.R[i])z+=g*x[l*b.n+j];for(let [l,g] of b.R[j])z+=g*x[i*b.n+l];y[k]=z}return y};
 for(;it<100&&rr>1e-26;it++){let z=mat(p),alpha=rr/dot(p,z);for(let i=0;i<L;i++){w[i]+=alpha*p[i];r[i]-=alpha*z[i]}let nr=dot(r,r),beta=nr/rr;for(let i=0;i<L;i++)p[i]=r[i]+beta*p[i];rr=nr}
 A(rr<1e-20,'CG');return {w,it,res:Math.sqrt(rr)}
}
let rows=[];for(let p of [3,4])for(let q of [3,4]){let a=cell(3,p,2),b=cell(2,q,1),c=cell(2,p,1),d=cell(3,q,2),v0=pair(c4,c1,g4.x,g1.x),v1=hop(c4,c1,a,b,v0,p,q),z1=inverse(a,b,v1),v2=hop(a,b,c,d,z1.w,p,q),z2=inverse(c,d,v2),v3=hop(c,d,c1,c4,z2.w,p,q),f=pair(c1,c4,g1.x,g4.x);rows.push({p,q,amp:dot(f,v3),cg:[z1.it,z2.it],res:[z1.res,z2.res],sourceNorm:norm(v1),twoNorm:norm(v2)})}
let bv=new Float64Array(c4.n);for(let i=0;i<c1.n;i++){let [m,e,g]=c1.B[i];if(m&28)continue;let ep=E[e].slice();for(let l of [0,2,4])ep[l]=mod(ep[l]-1);let coef=1,z=m;for(let j of [4,3,2]){coef*=sgn(z,j);z|=1<<j}let a=c4.id(z,en(ep),g);A(a!==undefined,'baryon creation');bv[a]+=coef*g1.x[i]}let Boverlap=dot(g4.x,bv);return {s1,s4,Boverlap,Bweight:Boverlap**2,Bnorm:norm(bv),checks,N1:{e:g1.e,parity:g1.parity,res:g1.res},N4:{e:g4.e,parity:g4.parity,res:g4.res},mass:M+g4.e-g1.e,rows};
};
console.log(JSON.stringify(solve(),null,2));
