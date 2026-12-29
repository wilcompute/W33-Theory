const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const norm=a=>Math.sqrt(dot(a,a));
const unit=a=>a.map(x=>x/norm(a));
function eig(A){let n=A.length,V=Array.from({length:n},(_,i)=>Float64Array.from({length:n},(_,j)=>+(i===j)));
for(let it=0;it<80;it++){let mx=0;for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){let a=A[p][q];mx=Math.max(mx,Math.abs(a));if(Math.abs(a)<1e-14)continue;let z=(A[q][q]-A[p][p])/(2*a),u=Math.sign(z||1)/(Math.abs(z)+Math.hypot(1,z)),c=1/Math.hypot(1,u),s=c*u;
A[p][p]-=u*a;A[q][q]+=u*a;A[p][q]=A[q][p]=0;
for(let k=0;k<n;k++){if(k!==p&&k!==q){let x=A[k][p],y=A[k][q];A[k][p]=A[p][k]=c*x-s*y;A[k][q]=A[q][k]=s*x+c*y;}let x=V[k][p],y=V[k][q];V[k][p]=c*x-s*y;V[k][q]=s*x+c*y;}}
if(mx<1e-12)break;}return Array.from({length:n},(_,j)=>({e:A[j][j],v:Float64Array.from(V,r=>r[j])})).sort((a,b)=>a.e-b.e);}
function lanczos(H,b,m=110){let Q=[unit(b)],d=[],sub=[],last=0;for(let k=0;k<m;k++){let z=H(Q[k]);d.push(dot(z,Q[k]));for(let j=0;j<=k;j++){let w=dot(z,Q[j]);for(let i=0;i<z.length;i++)z[i]-=w*Q[j][i];}for(let j=0;j<=k;j++){let w=dot(z,Q[j]);for(let i=0;i<z.length;i++)z[i]-=w*Q[j][i];}last=norm(z);if(last<1e-11||k===m-1)break;sub.push(last);Q.push(z.map(x=>x/last));}
let A=d.map((x,i)=>Float64Array.from(d,(_,j)=>i===j?x:Math.abs(i-j)===1?sub[Math.min(i,j)]:0));return eig(A).map(o=>({...o,w:o.v[0]**2,res:Math.abs(o.v.at(-1)*last),lift:()=>Float64Array.from(b,(_,i)=>Q.reduce((s,q,j)=>s+q[i]*o.v[j],0))}));}

function compact(R,kap,S=Infinity){
let states=[];for(let a=-R;a<=R;a++)for(let b=-R;b<=R;b++)states.push([a,b]);
let id=(a,b)=> Math.abs(a)>R||Math.abs(b)>R?-1:(a+R)*(2*R+1)+b+R,C=S*(S+1);
let flow=(a,b)=>[a,a,b-a,b,-b];
let transition=(a,b,da,db)=>{let e=flow(a,b),f=flow(a+da,b+db);if(f.some(x=>Math.abs(x)>S))return 0;return Math.sqrt(e.reduce((v,x,i)=>v*(x===f[i]?1:1-x*f[i]/C),1))};
let H=v=>Float64Array.from(v,(_,i)=>{let [a,b]=states[i],e=flow(a,b);return dot(e,e)/kap*v[i]-1.5*[[1,0],[-1,0],[0,1],[0,-1]].reduce((s,[da,db])=>{let j=id(a+da,b+db);return s+(j<0?0:transition(a,b,da,db)*v[j])},0);});
let base=Float64Array.from(states,([a,b])=>Math.exp(-.15*(a*a+b*b)));
let g=lanczos(H,base,75)[0],psi=unit(g.lift());
function B(da,db){return Float64Array.from(psi,(_,i)=>{let [a,b]=states[i];let j=id(a-da,b-db),k=id(a+da,b+db);return ((j<0?0:psi[j]*transition(a-da,b-db,da,db))-(k<0?0:psi[k]*transition(a+da,b+db,-da,-db)))/2;})}
let u=B(1,0),v=B(0,1),r=[u.map((x,i)=>x+v[i]),u.map((x,i)=>x-v[i])].map(b=>lanczos(H,b,65).filter(a=>a.w>1e-5).slice(0,4).map(a=>[a.e-g.e,a.w,a.res]));
return {R,kap,S,g:g.e,gres:norm(H(psi).map((x,i)=>x-g.e*psi[i])),r};}

function green(L,ns){let c=Float64Array.from({length:L},(_,i)=>Math.cos(2*Math.PI*i/L)),out=ns.map(n=>[n,0,0]);for(let i=0;i<L;i++)for(let j=0;j<L;j++)for(let k=0;k<L;k++){if(i+j+k===0)continue;let a=(i+j)%L,b=(i+k)%L,d=(j+k)%L,e=(i+j+k)%L,y=2*(7-c[i]-c[j]-c[k]-c[a]-c[b]-c[d]-c[e]);for(let o of out){let n=o[0];o[1]+=(c[n*i%L]-c[2*n*i%L])/y;o[2]+=(c[n*a%L]-c[2*n*a%L])/y;}}return out.map(([n,x,y])=>[n,16*Math.PI*Math.sqrt(3)*n*x/L**3,16*Math.PI*2*n*y/L**3]);}
console.log(JSON.stringify({spectra:[compact(6,30),compact(8,30),compact(8,30,16),compact(8,30,32),compact(8,30,64)],green:[green(64,[2,4,8]),green(128,[2,4,8])]},null,2));

