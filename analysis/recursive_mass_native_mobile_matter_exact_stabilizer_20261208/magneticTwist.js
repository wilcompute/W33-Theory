function periodicSpectrum(){
const R=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),assert=(x,m)=>{if(!x)throw Error(m||"assert")},pc=x=>{let n=0;while(x){x&=x-1;n++}return n},dot=(a,b)=>{let z=0;for(let i=0;i<a.length;i++)z+=a[i]*b[i];return z},shift=(i,d)=>i^(1<<d);
let trans=R(16).map(a=>{let out=[];for(let h=0;h<256;h++){let b=0,ok=true;for(let i=0;i<4;i++){let v=(a>>i&1);for(let d=0;d<2;d++)v+=(h>>(2*shift(i,d)+d)&1)-(h>>(2*i+d)&1);if(v<0||v>1){ok=false;break}b|=v<<i}if(ok)out.push({h,b,wx:(h&1)+(h>>4&1),wy:(h>>1&1)+(h>>3&1)})}return out});
function diag(a,b){let n=a.length,A=a.map((x,i)=>a.map((y,j)=>i===j?x:Math.abs(i-j)===1?b[Math.min(i,j)]:0)),U=R(n).map(i=>R(n).map(j=>+(i===j)));for(let sw=0;sw<60;sw++){let max=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){let z=A[i][j];max=Math.max(max,Math.abs(z));if(Math.abs(z)<1e-13)continue;let t=.5*Math.atan2(2*z,A[j][j]-A[i][i]),c=Math.cos(t),s=Math.sin(t),x=A[i][i],y=A[j][j];for(let k=0;k<n;k++)if(k!==i&&k!==j){let a=A[k][i],b=A[k][j];A[k][i]=A[i][k]=c*a-s*b;A[k][j]=A[j][k]=s*a+c*b}A[i][i]=c*c*x-2*c*s*z+s*s*y;A[j][j]=s*s*x+2*c*s*z+c*c*y;A[i][j]=A[j][i]=0;for(let k=0;k<n;k++){let a=U[k][i],b=U[k][j];U[k][i]=c*a-s*b;U[k][j]=s*a+c*b}}if(max<1e-11)break}return R(n).map(i=>({e:A[i][i],v:U.map(r=>r[i])})).sort((x,y)=>x.e-y.e)}
function lanc(app,v,m){let Q=[],a=[],b=[],last=0,n=Math.sqrt(dot(v,v));v=v.map(x=>x/n);for(let i=0;i<m;i++){Q.push(v);let w=app(v),z=dot(v,w);a.push(z);for(let pass=0;pass<2;pass++)for(let q of Q){let x=dot(q,w);for(let j=0;j<w.length;j++)w[j]-=x*q[j]}last=Math.sqrt(dot(w,w));if(last<1e-11||i===m-1)break;b.push(last);v=w.map(x=>x/last)}return {Q,E:diag(a,b),last}}

let out=[];for(let L of [2,3]){let states=[],powers=R(12*L).map(i=>2**i),bit=(x,i)=>Math.floor(x/powers[i])%2;
function rec(a,start,z,x,wx,wy){if(z===L){if(a===start&&wx===L&&wy===L)states.push(x);return}for(let t of trans[a])if(wx+t.wx<=L&&wy+t.wy<=L)rec(t.b,start,z+1,x+(t.h+256*t.b)*2**(12*z),wx+t.wx,wy+t.wy)}
for(let a of R(16).filter(x=>pc(x)===2))rec(a,a,0,0,0,0);
let index=new Map(states.map((x,i)=>[x,i])),E=(z,i,d)=>12*z+(d===2?8+i:2*i+d),fwd=(z,i,d)=>d===2?[(z+1)%L,i]:[z,shift(i,d)],faces=[];
for(let z of R(L))for(let i of R(4))for(let a=0;a<3;a++)for(let b=a+1;b<3;b++){let [za,ia]=fwd(z,i,a),[zb,ib]=fwd(z,i,b);faces.push({p:[E(z,i,a),E(za,ia,b),E(zb,ib,a),E(z,i,b)],z,i,a,b})}
let adj=states.map(x=>{let a=[];for(let [f,{p}] of faces.entries()){let s=bit(x,p[0]);if(bit(x,p[1])===s&&bit(x,p[2])===1-s&&bit(x,p[3])===1-s){let y=x+sum(p.map(j=>(1-2*bit(x,j))*powers[j])),k=index.get(y);assert(k!==undefined,"winding");a.push([k,f,2*s-1])}}return a}),seen=new Set(),components=[];for(let i of R(states.length))if(!seen.has(i)){let q=[i];seen.add(i);for(let j=0;j<q.length;j++)for(let [k] of adj[q[j]])if(!seen.has(k)){seen.add(k);q.push(k)}components.push(q)}components.sort((a,b)=>b.length-a.length);let q=components[0],lookup=new Int32Array(states.length).fill(-1);q.forEach((x,i)=>lookup[x]=i);let D=q.length,nb=q.map(i=>adj[i].map(([j,f,s])=>[lookup[j],f,s])),O=q.map(i=>sum(R(L).flatMap(z=>R(4).map(v=>Math.cos(2*Math.PI*z/L)*(bit(states[i],E(z,v,0))-.5))))),results=[];
for(let V of [.5,1]){let app=v=>Float64Array.from(nb,(a,i)=>V*a.length*v[i]-sum(a.map(([j])=>v[j]))),psi=new Float64Array(D).fill(1/Math.sqrt(D)),energy=0,err=0;if(V!==1){let g=lanc(app,psi,Math.min(55,D)),e=g.E[0];psi.fill(0);for(let i=0;i<g.Q.length;i++)for(let j=0;j<D;j++)psi[j]+=e.v[i]*g.Q[i][j];let w=app(psi);energy=dot(w,psi);err=Math.sqrt(sum(Array.from(w,(x,i)=>(x-energy*psi[i])**2)))}
let response=[];
for(let mode of ["uniform","gradient"]){let jvec=new Float64Array(D),dia=0;for(let i=0;i<D;i++)for(let [j,f,s] of nb[i]){let p=faces[f];if(p.a!==0||p.b!==2)continue;let c=mode==="uniform"?1:Math.sin(2*Math.PI*(p.z+.5)/L);jvec[i]+=s*c*psi[j];dia+=psi[i]*psi[j]*c*c}
let overlap=dot(psi,jvec);for(let i=0;i<D;i++)jvec[i]-=overlap*psi[i];
let x=new Float64Array(D),r=jvec.slice(),p=r.slice(),rr=dot(r,r),iter=0;for(;iter<240&&rr>1e-22;iter++){let w=app(p),z=dot(psi,p);for(let i=0;i<D;i++)w[i]+=-energy*p[i]+z*psi[i];let den=dot(p,w);assert(den>0);let alpha=rr/den;for(let i=0;i<D;i++){x[i]+=alpha*p[i];r[i]-=alpha*w[i]}let nr=dot(r,r),beta=nr/rr;for(let i=0;i<D;i++)p[i]=r[i]+beta*p[i];rr=nr}
let param=2*dot(x,jvec),curvature=dia-param;if(mode==="gradient")assert(Math.abs(curvature)<1e-8);response.push({mode,dia,param,curvature,perPlaquette:curvature/(4*L),currentNorm:Math.sqrt(dot(jvec,jvec)),residual:Math.sqrt(rr),iter})}
results.push({V,energy,err,response})}
out.push({L,total:states.length,components:components.map(q=>q.length),largest:D,results})}return out}





console.log(JSON.stringify(periodicSpectrum(),null,2));
