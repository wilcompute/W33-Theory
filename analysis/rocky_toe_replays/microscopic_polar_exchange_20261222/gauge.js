// Standalone Node replay of shared-root transport, local spectrum and neutral cross-check.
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
const paths={0:[],1:[0,1],2:[0],3:[2],4:[4]};
function hop(a,b,c,d,v,ch,perm){let out=new Float64Array(c.n*d.n);for(let p of ch){let q=perm[p];for(let i=0;i<a.n;i++){let [m,e,g]=a.B[i];if(!bit(m,p))continue;let ep=E[e].slice();for(let l of paths[p])ep[l]=mod(ep[l]+1);let k=c.id(m^(1<<p),en(ep),g);for(let j=0;j<b.n;j++){let [n,f,h]=b.B[j];if(bit(n,q))continue;let fp=E[f].slice();for(let l of paths[q])fp[l]=mod(fp[l]-1);let l=d.id(n^(1<<q),en(fp),h);A(k!==undefined&&l!==undefined,'bridge');out[k*d.n+l]+=-sgn(m,p)*sgn(n,q)*(1-2*((a.N-1)%2))*v[i*b.n+j]}}}return out}
function inverse(a,b,v,shift=M+D-base){let L=a.n*b.n,w=new Float64Array(L),r=v.slice(),p=r.slice(),rr=dot(r,r),it=0;
 const mat=x=>{let y=new Float64Array(L);for(let i=0;i<a.n;i++)for(let j=0;j<b.n;j++){let k=i*b.n+j,z=shift*x[k];for(let [l,g] of a.R[i])z+=g*x[l*b.n+j];for(let [l,g] of b.R[j])z+=g*x[i*b.n+l];y[k]=z}return y};
 for(;it<100&&rr>1e-26;it++){let z=mat(p),alpha=rr/dot(p,z);for(let i=0;i<L;i++){w[i]+=alpha*p[i];r[i]-=alpha*z[i]}let nr=dot(r,r),beta=nr/rr;for(let i=0;i<L;i++)p[i]=r[i]+beta*p[i];rr=nr}
 A(rr<1e-20,'CG');return {w,it,res:Math.sqrt(rr)}
}
let rows=[];let a=cell(3,0,2),b=cell(2,0,1),c=cell(2,0,1),d=cell(3,0,2),v0=pair(c4,c1,g4.x,g1.x),f=pair(c1,c4,g1.x,g4.x);
for(let fixed of [0,1,2,5]){
let ch=fixed===5?[0,1,2,3,4]:[fixed,3,4],triples=[];for(let i=0;i<ch.length;i++)for(let j=i+1;j<ch.length;j++)for(let k=j+1;k<ch.length;k++)triples.push([ch[i],ch[j],ch[k]]);
let ovs=[];for(let tri of triples){let bv=new Float64Array(c4.n),mask=tri.reduce((a,b)=>a|(1<<b),0);for(let i=0;i<c1.n;i++){let [m,e,g]=c1.B[i];if(m&mask)continue;let ep=E[e].slice();for(let j of tri)for(let l of paths[j])ep[l]=mod(ep[l]-1);let coef=1,z=m;for(let j of tri.slice().reverse()){coef*=sgn(z,j);z|=1<<j}let k=c4.id(z,en(ep),g);A(k!==undefined,'B');bv[k]+=coef*g1.x[i]}
ovs.push(dot(g4.x,bv))}let weight=ovs.reduce((s,v)=>s+v*v,0);
for(let perm of [[0,1,2,3,4],[0,1,2,4,3]]){
let v1=hop(c4,c1,a,b,v0,ch,perm),u2=hop(a,b,c,d,v1,ch,perm),u3=hop(c,d,c1,c4,u2,ch,perm),raw=dot(f,u3),z1=inverse(a,b,v1),v2=hop(a,b,c,d,z1.w,ch,perm),z2=inverse(c,d,v2),v3=hop(c,d,c1,c4,z2.w,ch,perm);A(Math.abs(Math.abs(raw)-6*weight)<1e-11,'triple identity');rows.push({ch,perm,ovs,Bweight:weight,raw,amp:dot(f,v3),ratio:Math.abs(dot(f,v3)/(-3.576164024790591e-16)),denPred:raw/(M+D-base)**2,cg:[z1.it,z2.it],res:[z1.res,z2.res]})}
}
let x=c1.B.map((_,i)=>Math.sin(.93*i+.2)),orth=w=>{let a=dot(w,g1.x),z=w.map((v,i)=>v-a*g1.x[i]),nz=norm(z);return z.map(v=>v/nz)};x=orth(x);let e=0,res=0;for(let it=0;it<20000;it++){let y=mv(c1,x);e=dot(x,y);res=norm(y.map((v,i)=>v-e*x[i]));if(res<1e-10)break;x=orth(x.map((v,i)=>20*v-y[i]))}A(Math.abs(e-s1.low[1])<1e-9,'first excited');let a0=cell(0,0,2),b2=cell(2,0,1),iv=pair(c1,c1,x,g1.x),fv=pair(c1,c1,g1.x,x),neutral=[];
for(let ch of [[0,3,4],[1,3,4],[2,3,4],[0,1,2,3,4]])for(let perm of [[0,1,2,3,4],[0,1,2,4,3]]){let v=hop(c1,c1,a0,b2,iv,ch,perm),w=hop(c1,c1,a0,b2,fv,ch,perm),z=inverse(a0,b2,v,2*M+D-g1.e-e);neutral.push({ch,perm,amp:-2*dot(w,z.w),res:z.res})}
return {s1,s4,checks,mass:M+g4.e-g1.e,rows,neutral,exResid:res};
};
console.log(JSON.stringify(solve(),null,2));
