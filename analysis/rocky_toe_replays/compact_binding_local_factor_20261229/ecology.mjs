function run(){
const n=2,ell=2,T=n+ell+1,end=T+2;
function clone(s){return JSON.parse(JSON.stringify(s));}
function graph(N,Rmax,mode,bathMode,move=true){
function idx(j){return (j+N)%N;}
let seeds=[0,N===6?3:2],s={k:Array(N).fill(1),R:Array(N).fill(mode==='shifted'?0:1),b:Array.from({length:N},(_,i)=>[+(bathMode!=='empty'&&!seeds.includes(i)),0]),x:Array(N).fill(-1),g:Array(N).fill(0),L:Array(N).fill(0),c:Array(N).fill(0),d:Array(N).fill(0),h:Array(N).fill(0),rail:Array.from({length:N},(_,i)=>i===1&&Rmax?1:0)};s.x[0]=0;s.x[seeds[1]]=1;s.g[0]=2;s.g[seeds[1]]=3;
function energy(s){return s.x.filter(v=>v>=0).length+s.L.reduce((x,y)=>x+y,0)+s.b.flat().reduce((x,y)=>x+y,0)+s.rail.filter(x=>x>0).length;}
function update(s,i,a){let active=j=>s.x[j]>=0,busy=j=>{if(s.c[j]>0&&s.c[j]<end)return true;for(let h of [idx(j-1),idx(j+1)])if(s.c[h]>0&&s.c[h]<end&&idx(h+s.d[h])===j)return true;return false;},c=s.c[i],d=s.d[i],j=idx(i+d);
 if(a<2){let dir=a===0?-1:1,h=idx(i+dir);if(c===0&&!active(i)&&active(h)&&!busy(i)&&!busy(h)){s.c[i]=1;s.d[i]=dir;return true;}if(c===1&&d===dir){s.c[i]=0;s.d[i]=0;return true;}return false;}
 if(a===6){let h=idx(i+1);if(move&&((s.rail[i]===0)!==(s.rail[h]===0))){[s.rail[i],s.rail[h]]=[s.rail[h],s.rail[i]];return true;}return false;}if(a>=4){if(c!==end||!active(i))return false;if(a===4&&!s.h[i]&&s.rail[i]===1){s.h[i]=1;s.rail[i]=2;return true;}if(a===5&&s.h[i]&&s.rail[i]===2){s.h[i]=0;s.rail[i]=1;return true;}return false;}
 function gate(t){let gene=s.x[j],key=gene===0||mode==='same'?0:s.k[i],r=(s.R[i]-key+n)%n;
 if(t<n){if(s.L[i]===0&&r===0&&s.b[i][t]){s.L[i]=1;r=t;s.b[i][t]=0;}else if(s.L[i]===1&&r===t&&!s.b[i][t]){s.L[i]=0;r=0;s.b[i][t]=1;}s.R[i]=(r+key)%n;}
 else if(t<n+ell){if(s.L[i])s.g[i]^=s.g[j]&(1<<(t-n));}
 else {if(s.x[i]<0&&s.L[i]){s.x[i]=gene;s.L[i]=0;}else if(s.x[i]===gene&&!s.L[i]){s.x[i]=-1;s.L[i]=1;}}}
 if(a===2&&c>=1&&c<end){if(c<=T)gate(c-1);s.c[i]++;return true;}
 if(a===3&&c>=2){if(c===end&&(s.h[i]||!active(j)||busy(i)||busy(j)))return false;if(c<=T+1)gate(c-2);s.c[i]--;return true;}return false;
}
let list=[s],id=new Map([[JSON.stringify(s),0]]),adj=[],E=energy(s),edges=0;
for(let z=0;z<list.length;z++){let x=list[z],row=[];for(let i=0;i<N;i++)for(let a=0;a<7;a++){let y=clone(x);if(!update(y,i,a))continue;if(energy(y)!==E||y.h.reduce((a,b)=>a+b,0)!==y.rail.filter(x=>x===2).length)throw Error('energy');let back=clone(y),ia=a<2?a:a<4?5-a:a<6?9-a:6;if(!update(back,i,ia)||JSON.stringify(back)!==JSON.stringify(x))throw Error('inverse');let key=JSON.stringify(y),j=id.get(key);if(j===undefined){j=list.length;id.set(key,j);list.push(y);}row.push([j,a===4||a===5?2:1]);}adj[z]=row;edges+=row.length;if(list.length>150000)throw Error('large graph');}
for(let i=0;i<adj.length;i++)for(let [j,w] of adj[i])if(!adj[j].some(([k,v])=>k===i&&w===v))throw Error('symmetry');
let obs=list.map(s=>{let A=s.x.filter(x=>x===0).length,B=s.x.filter(x=>x===1).length,h=s.h.reduce((x,y)=>x+y,0),complete=s.c.filter(x=>x===end).length,t=s.b.flat().reduce((x,y)=>x+y,0),L=s.L.reduce((x,y)=>x+y,0);return [A,B,h,complete,t,L]});
return {adj,obs,N,Rmax,mode,bathMode,move,states:list.length,edges:edges/2,E,maxRow:Math.max(...adj.map(a=>a.reduce((s,x)=>s+x[1],0)))};
}
function evolve(g,tmax=50,dt=.1){let d=g.states,re=new Float64Array(d),im=new Float64Array(d);re[0]=1;let rows=[],maxErr=0;function action(a){let b=new Float64Array(d);for(let i=0;i<d;i++)for(let [j,w] of g.adj[i])b[i]+=w*a[j];return b;}
function step(sign){let a=re.slice(),b=im.slice();for(let k=1;k<=16;k++){let x=action(b),y=action(a);for(let i=0;i<d;i++){x[i]*=sign*dt/k;y[i]*=-sign*dt/k;re[i]+=x[i];im[i]+=y[i];}a=x;b=y;}}
function measure(t){let v=Array(6).fill(0),norm=0,multi=0;for(let i=0;i<d;i++){let p=re[i]**2+im[i]**2;norm+=p;for(let k=0;k<6;k++)v[k]+=p*g.obs[i][k];if(g.obs[i][0]+g.obs[i][1]>=4)multi+=p;}maxErr=Math.max(maxErr,Math.abs(norm-1));return {t,v,norm,multi};}
for(let k=0;k<=Math.round(tmax/dt);k++){if(k%10===0)rows.push(measure(k*dt));if(k<Math.round(tmax/dt))step(1);}
for(let k=0;k<Math.round(tmax/dt);k++)step(-1);let inverse=1-re[0]**2-im[0]**2;
if(Math.abs(inverse)>1e-7||maxErr>1e-7)throw Error('unitarity');let mean=Array.from({length:6},(_,i)=>rows.filter(r=>r.t>=10).reduce((s,r)=>s+r.v[i],0)/rows.filter(r=>r.t>=10).length);
return {...g,adj:undefined,obs:undefined,rows,mean,maxErr,inverse};}

function cheb(g,tmax=20,step=1,extra=0){
let D=g.states,rho=g.maxRow,M=Math.ceil(rho*tmax+60+5*Math.sqrt(rho*tmax))+extra,Q=2*(M+1),times=Array.from({length:Math.round(tmax/step)+1},(_,i)=>i*step);
let offsets=new Int32Array(D+1),indices=new Int32Array(2*g.edges),weights=new Float64Array(2*g.edges),q=0;
for(let i=0;i<D;i++){offsets[i]=q;for(let [j,w] of g.adj[i]){indices[q]=j;weights[q++]=w/rho;}}offsets[D]=q;
function action(a,b){for(let i=0;i<D;i++){let z=0;for(let q=offsets[i];q<offsets[i+1];q++)z+=weights[q]*a[indices[q]];b[i]=z;}}
function coeff(t){let c=new Float64Array(M+1);for(let j=0;j<Q;j++){let theta=Math.PI*(j+.5)/Q,x=Math.cos(theta),ar=Math.cos(rho*t*x),ai=-Math.sin(rho*t*x),u=1,v=x;c[0]+=ar/Q;c[1]+=2*ai*v/Q;for(let k=2;k<=M;k++){let w=2*x*v-u;c[k]+=2*(k%2?ai:ar)*w/Q;u=v;v=w;}}return c;}
let cs=times.map(coeff),rs=times.map(()=>new Float64Array(D)),is=times.map(()=>new Float64Array(D));
let a=new Float64Array(D),b=new Float64Array(D),z=new Float64Array(D);a[0]=1;action(a,b);
for(let j=0;j<times.length;j++){rs[j][0]=cs[j][0];for(let i=0;i<D;i++)is[j][i]=cs[j][1]*b[i];}
for(let k=2;k<=M;k++){action(b,z);for(let i=0;i<D;i++)z[i]=2*z[i]-a[i];for(let j=0;j<times.length;j++){let f=cs[j][k],dest=k%2?is[j]:rs[j];if(Math.abs(f)<1e-15)continue;for(let i=0;i<D;i++)dest[i]+=f*z[i];}[a,b,z]=[b,z,a];}
let rows=[],maxErr=0;for(let j=0;j<times.length;j++){let norm=0,v=Array(6).fill(0),multi=0;for(let i=0;i<D;i++){let p=rs[j][i]**2+is[j][i]**2;norm+=p;for(let k=0;k<6;k++)v[k]+=p*g.obs[i][k];if(g.obs[i][0]+g.obs[i][1]>=4)multi+=p;}maxErr=Math.max(maxErr,Math.abs(norm-1));rows.push({t:times[j],v,norm,multi});}
let end=times.length-1;
function reverseComponent(src,real){let a=src.slice(),b=new Float64Array(D),z=new Float64Array(D),r=src.map(x=>x*cs[end][0]),i=new Float64Array(D);action(a,b);for(let j=0;j<D;j++)i[j]=-cs[end][1]*b[j];for(let k=2;k<=M;k++){action(b,z);for(let j=0;j<D;j++)z[j]=2*z[j]-a[j];let f=cs[end][k],dest=k%2?i:r;if(k%2)f=-f;if(Math.abs(f)>=1e-15)for(let j=0;j<D;j++)dest[j]+=f*z[j];[a,b,z]=[b,z,a];}return [r,i];}
let [rr,ri]=reverseComponent(rs[end],true),[ir,ii]=reverseComponent(is[end],false);let inverseError=0;for(let i=0;i<D;i++)inverseError+=(rr[i]-ii[i]-(i===0?1:0))**2+(ri[i]+ir[i])**2;inverseError=Math.sqrt(inverseError);
if(maxErr>1e-8||inverseError>1e-8)throw Error('norm or inverse');
let late=rows.filter(r=>r.t>=tmax/2),mean=Array.from({length:6},(_,i)=>late.reduce((s,r)=>s+r.v[i],0)/late.length);
return {...g,adj:undefined,obs:undefined,rows,mean,maxErr,inverseError,M,Q};
}
let out=[];for(let [N,R,mode,fuel,mv] of [[4,0,'aligned','hot',false],[4,1,'aligned','hot',false],[4,1,'aligned','hot',true],[5,0,'aligned','hot',false],[5,1,'aligned','hot',false],[5,1,'aligned','hot',true],[5,1,'shifted','hot',true],[5,1,'same','hot',true],[5,1,'aligned','empty',true],[6,0,'aligned','hot',false],[6,1,'aligned','hot',true]]){let g=graph(N,R,mode,fuel,mv);out.push(cheb(g,N===6?20:30,N===6?2:1));}return out;}
function runDesc(){
const n=2,ell=2,T=n+ell+1,end=T+2;
function clone(s){return JSON.parse(JSON.stringify(s));}
function graph(N,Rmax,mode,bathMode,move=true){
function idx(j){return (j+N)%N;}
let seeds=[0,N===6?3:2],s={k:Array(N).fill(1),R:Array(N).fill(mode==='shifted'?0:1),b:Array.from({length:N},(_,i)=>[+(bathMode!=='empty'&&!seeds.includes(i)),0]),x:Array(N).fill(-1),g:Array(N).fill(0),L:Array(N).fill(0),c:Array(N).fill(0),d:Array(N).fill(0),h:Array(N).fill(0),rail:Array.from({length:N},(_,i)=>i===1&&Rmax?1:0)};s.x[0]=0;s.x[seeds[1]]=1;s.g[0]=2;s.g[seeds[1]]=3;
function energy(s){return s.x.filter(v=>v>=0).length+s.L.reduce((x,y)=>x+y,0)+s.b.flat().reduce((x,y)=>x+y,0)+s.rail.filter(x=>x>0).length;}
function update(s,i,a){let active=j=>s.x[j]>=0,busy=j=>{if(s.c[j]>0&&s.c[j]<end)return true;for(let h of [idx(j-1),idx(j+1)])if(s.c[h]>0&&s.c[h]<end&&idx(h+s.d[h])===j)return true;return false;},c=s.c[i],d=s.d[i],j=idx(i+d);
 if(a<2){let dir=a===0?-1:1,h=idx(i+dir);if(c===0&&!active(i)&&active(h)&&!busy(i)&&!busy(h)){s.c[i]=1;s.d[i]=dir;return true;}if(c===1&&d===dir){s.c[i]=0;s.d[i]=0;return true;}return false;}
 if(a===6){let h=idx(i+1);if(move&&((s.rail[i]===0)!==(s.rail[h]===0))){[s.rail[i],s.rail[h]]=[s.rail[h],s.rail[i]];return true;}return false;}if(a>=4){if(c!==end||!active(i))return false;if(a===4&&!s.h[i]&&s.rail[i]===1){s.h[i]=1;s.rail[i]=2;return true;}if(a===5&&s.h[i]&&s.rail[i]===2){s.h[i]=0;s.rail[i]=1;return true;}return false;}
 function gate(t){let gene=s.x[j],key=gene===0||mode==='same'?0:s.k[i],r=(s.R[i]-key+n)%n;
 if(t<n){if(s.L[i]===0&&r===0&&s.b[i][t]){s.L[i]=1;r=t;s.b[i][t]=0;}else if(s.L[i]===1&&r===t&&!s.b[i][t]){s.L[i]=0;r=0;s.b[i][t]=1;}s.R[i]=(r+key)%n;}
 else if(t<n+ell){if(s.L[i])s.g[i]^=s.g[j]&(1<<(t-n));}
 else {if(s.x[i]<0&&s.L[i]){s.x[i]=gene;s.L[i]=0;}else if(s.x[i]===gene&&!s.L[i]){s.x[i]=-1;s.L[i]=1;}}}
 if(a===2&&c>=1&&c<end){if(c<=T)gate(c-1);s.c[i]++;return true;}
 if(a===3&&c>=2){if(c===end&&(s.h[i]||!active(j)||busy(i)||busy(j)))return false;if(c<=T+1)gate(c-2);s.c[i]--;return true;}return false;
}
let list=[s],id=new Map([[JSON.stringify(s),0]]),adj=[],E=energy(s),edges=0;
for(let z=0;z<list.length;z++){let x=list[z],row=[];for(let i=0;i<N;i++)for(let a=0;a<7;a++){let y=clone(x);if(!update(y,i,a))continue;if(energy(y)!==E||y.h.reduce((a,b)=>a+b,0)!==y.rail.filter(x=>x===2).length)throw Error('energy');let back=clone(y),ia=a<2?a:a<4?5-a:a<6?9-a:6;if(!update(back,i,ia)||JSON.stringify(back)!==JSON.stringify(x))throw Error('inverse');let key=JSON.stringify(y),j=id.get(key);if(j===undefined){j=list.length;id.set(key,j);list.push(y);}row.push([j,a===4||a===5?2:1]);}adj[z]=row;edges+=row.length;if(list.length>150000)throw Error('large graph');}
for(let i=0;i<adj.length;i++)for(let [j,w] of adj[i])if(!adj[j].some(([k,v])=>k===i&&w===v))throw Error('symmetry');
let obs=list.map(s=>{let A=s.x.filter(x=>x===0).length,B=s.x.filter(x=>x===1).length,h=s.h.reduce((x,y)=>x+y,0),complete=s.c.filter(x=>x===end).length,t=s.b.flat().reduce((x,y)=>x+y,0),L=s.L.reduce((x,y)=>x+y,0);let desc=s.x.filter((x,i)=>x>=0&&s.c[i]>0&&!seeds.includes(idx(i+s.d[i]))).length;for(let i=0;i<N;i++)if(s.x[i]>=0&&s.g[i]!==s.x[i]+2)throw Error('inheritance');return [A,B,h,complete,t,L,desc]});
return {adj,obs,N,Rmax,mode,bathMode,move,states:list.length,edges:edges/2,E,maxRow:Math.max(...adj.map(a=>a.reduce((s,x)=>s+x[1],0)))};
}
function evolve(g,tmax=50,dt=.1){let d=g.states,re=new Float64Array(d),im=new Float64Array(d);re[0]=1;let rows=[],maxErr=0;function action(a){let b=new Float64Array(d);for(let i=0;i<d;i++)for(let [j,w] of g.adj[i])b[i]+=w*a[j];return b;}
function step(sign){let a=re.slice(),b=im.slice();for(let k=1;k<=16;k++){let x=action(b),y=action(a);for(let i=0;i<d;i++){x[i]*=sign*dt/k;y[i]*=-sign*dt/k;re[i]+=x[i];im[i]+=y[i];}a=x;b=y;}}
function measure(t){let v=Array(7).fill(0),norm=0,multi=0;for(let i=0;i<d;i++){let p=re[i]**2+im[i]**2;norm+=p;for(let k=0;k<7;k++)v[k]+=p*g.obs[i][k];if(g.obs[i][0]+g.obs[i][1]>=4)multi+=p;}maxErr=Math.max(maxErr,Math.abs(norm-1));return {t,v,norm,multi};}
for(let k=0;k<=Math.round(tmax/dt);k++){if(k%10===0)rows.push(measure(k*dt));if(k<Math.round(tmax/dt))step(1);}
for(let k=0;k<Math.round(tmax/dt);k++)step(-1);let inverse=1-re[0]**2-im[0]**2;
if(Math.abs(inverse)>1e-7||maxErr>1e-7)throw Error('unitarity');let mean=Array.from({length:7},(_,i)=>rows.filter(r=>r.t>=10).reduce((s,r)=>s+r.v[i],0)/rows.filter(r=>r.t>=10).length);
return {...g,adj:undefined,obs:undefined,rows,mean,maxErr,inverse};}

function cheb(g,tmax=20,step=1,extra=0){
let D=g.states,rho=g.maxRow,M=Math.ceil(rho*tmax+60+5*Math.sqrt(rho*tmax))+extra,Q=2*(M+1),times=Array.from({length:Math.round(tmax/step)+1},(_,i)=>i*step);
let offsets=new Int32Array(D+1),indices=new Int32Array(2*g.edges),weights=new Float64Array(2*g.edges),q=0;
for(let i=0;i<D;i++){offsets[i]=q;for(let [j,w] of g.adj[i]){indices[q]=j;weights[q++]=w/rho;}}offsets[D]=q;
function action(a,b){for(let i=0;i<D;i++){let z=0;for(let q=offsets[i];q<offsets[i+1];q++)z+=weights[q]*a[indices[q]];b[i]=z;}}
function coeff(t){let c=new Float64Array(M+1);for(let j=0;j<Q;j++){let theta=Math.PI*(j+.5)/Q,x=Math.cos(theta),ar=Math.cos(rho*t*x),ai=-Math.sin(rho*t*x),u=1,v=x;c[0]+=ar/Q;c[1]+=2*ai*v/Q;for(let k=2;k<=M;k++){let w=2*x*v-u;c[k]+=2*(k%2?ai:ar)*w/Q;u=v;v=w;}}return c;}
let cs=times.map(coeff),rs=times.map(()=>new Float64Array(D)),is=times.map(()=>new Float64Array(D));
let a=new Float64Array(D),b=new Float64Array(D),z=new Float64Array(D);a[0]=1;action(a,b);
for(let j=0;j<times.length;j++){rs[j][0]=cs[j][0];for(let i=0;i<D;i++)is[j][i]=cs[j][1]*b[i];}
for(let k=2;k<=M;k++){action(b,z);for(let i=0;i<D;i++)z[i]=2*z[i]-a[i];for(let j=0;j<times.length;j++){let f=cs[j][k],dest=k%2?is[j]:rs[j];if(Math.abs(f)<1e-15)continue;for(let i=0;i<D;i++)dest[i]+=f*z[i];}[a,b,z]=[b,z,a];}
let rows=[],maxErr=0;for(let j=0;j<times.length;j++){let norm=0,v=Array(7).fill(0),multi=0;for(let i=0;i<D;i++){let p=rs[j][i]**2+is[j][i]**2;norm+=p;for(let k=0;k<7;k++)v[k]+=p*g.obs[i][k];if(g.obs[i][0]+g.obs[i][1]>=4)multi+=p;}maxErr=Math.max(maxErr,Math.abs(norm-1));rows.push({t:times[j],v,norm,multi});}
let end=times.length-1;
function reverseComponent(src,real){let a=src.slice(),b=new Float64Array(D),z=new Float64Array(D),r=src.map(x=>x*cs[end][0]),i=new Float64Array(D);action(a,b);for(let j=0;j<D;j++)i[j]=-cs[end][1]*b[j];for(let k=2;k<=M;k++){action(b,z);for(let j=0;j<D;j++)z[j]=2*z[j]-a[j];let f=cs[end][k],dest=k%2?i:r;if(k%2)f=-f;if(Math.abs(f)>=1e-15)for(let j=0;j<D;j++)dest[j]+=f*z[j];[a,b,z]=[b,z,a];}return [r,i];}
let [rr,ri]=reverseComponent(rs[end],true),[ir,ii]=reverseComponent(is[end],false);let inverseError=0;for(let i=0;i<D;i++)inverseError+=(rr[i]-ii[i]-(i===0?1:0))**2+(ri[i]+ir[i])**2;inverseError=Math.sqrt(inverseError);
if(maxErr>1e-8||inverseError>1e-8)throw Error('norm or inverse');
let late=rows.filter(r=>r.t>=tmax/2),mean=Array.from({length:7},(_,i)=>late.reduce((s,r)=>s+r.v[i],0)/late.length);
return {...g,adj:undefined,obs:undefined,rows,mean,maxErr,inverseError,M,Q};
}
let out=[];for(let [N,R,mode,fuel,mv] of [[5,1,'aligned','hot',true],[6,1,'aligned','hot',true]]){let g=graph(N,R,mode,fuel,mv);out.push(cheb(g,20,2,20));}return out;}
function grammar(){
const n=9,F=2,A=0,B=1,idx=(i,j)=>3*i+j,S=Array.from({length:n},(_,i)=>idx(i%3,Math.floor(i/3))),counts={all:0,A:0,B:0,both:0,any:0,reflection:0,reflectionCopy:0},p=Array(n).fill(-1);
function rec(){let i=p.indexOf(-1);if(i<0){let a=p[idx(A,F)]===idx(A,A)||p[idx(F,A)]===idx(A,A),b=p[idx(B,F)]===idx(B,B)||p[idx(F,B)]===idx(B,B),r=p.every((x,i)=>p[S[i]]===S[x]);counts.all++;counts.A+=a;counts.B+=b;counts.both+=a&&b;counts.any+=a||b;counts.reflection+=r;counts.reflectionCopy+=r&&(a||b);return;}p[i]=i;rec();p[i]=-1;for(let j=i+1;j<n;j++)if(p[j]<0){p[i]=j;p[j]=i;rec();p[i]=p[j]=-1;}}
rec();if(counts.all!==2620||counts.A!==464||counts.B!==464||counts.both!==104||counts.any!==824||counts.reflectionCopy!==0)throw Error('census');
let sym=[];for(let t of [0,.25,.5,1,1.5707963267948966]){let prob=.5*Math.sin(t)**2;let anti=.5;let other=.5*Math.cos(t)**2;sym.push({t,prob,anti,other,norm:prob+anti+other});}
return {counts,sym};
}
function minimal(){
function graph(N,mode){let p=Array.from({length:N},(_,i)=>3**i),initial=2*(3**N-1)/2;if(mode!=='blank')initial-=2*p[0]+p[Math.floor(N/2)];let states=[initial],ids=new Map([[initial,0]]),adj=[],obs=[],edges=0;let g=1/Math.sqrt(2);
for(let z=0;z<states.length;z++){let s=states[z],a=Array.from({length:N},(_,i)=>Math.floor(s/p[i])%3),row=[];function add(x){let j=ids.get(x);if(j===undefined){j=states.length;ids.set(x,j);states.push(x);}row.push([j,g]);}
for(let i=0;i<N;i++){let j=(i+1)%N,A=a[i],B=a[j];if(A<2&&B===2)add(s+(A-2)*p[j]);else if(A===2&&B<2)add(s+(B-2)*p[i]);else if(A===B&&A<2){add(s+(2-A)*p[i]);add(s+(2-A)*p[j]);}}
adj[z]=row;edges+=row.length;let A=a.filter(x=>x===0).length,B=a.filter(x=>x===1).length;obs.push([A,B,0,0,N-A-B,0]);}
for(let i=0;i<adj.length;i++)for(let [j,w] of adj[i])if(adj[i].filter(x=>x[0]===j).length!==adj[j].filter(x=>x[0]===i).length)throw Error('symmetry');
return {N,mode,states:states.length,edges:edges/2,maxRow:Math.max(1,...adj.map(a=>a.length*g)),adj,obs};
}
function cheb(g,tmax=20,step=1,extra=0){
let D=g.states,rho=g.maxRow,M=Math.ceil(rho*tmax+60+5*Math.sqrt(rho*tmax))+extra,Q=2*(M+1),times=Array.from({length:Math.round(tmax/step)+1},(_,i)=>i*step);
let offsets=new Int32Array(D+1),indices=new Int32Array(2*g.edges),weights=new Float64Array(2*g.edges),q=0;
for(let i=0;i<D;i++){offsets[i]=q;for(let [j,w] of g.adj[i]){indices[q]=j;weights[q++]=w/rho;}}offsets[D]=q;
function action(a,b){for(let i=0;i<D;i++){let z=0;for(let q=offsets[i];q<offsets[i+1];q++)z+=weights[q]*a[indices[q]];b[i]=z;}}
function coeff(t){let c=new Float64Array(M+1);for(let j=0;j<Q;j++){let theta=Math.PI*(j+.5)/Q,x=Math.cos(theta),ar=Math.cos(rho*t*x),ai=-Math.sin(rho*t*x),u=1,v=x;c[0]+=ar/Q;c[1]+=2*ai*v/Q;for(let k=2;k<=M;k++){let w=2*x*v-u;c[k]+=2*(k%2?ai:ar)*w/Q;u=v;v=w;}}return c;}
let cs=times.map(coeff),rs=times.map(()=>new Float64Array(D)),is=times.map(()=>new Float64Array(D));
let a=new Float64Array(D),b=new Float64Array(D),z=new Float64Array(D);a[0]=1;action(a,b);
for(let j=0;j<times.length;j++){rs[j][0]=cs[j][0];for(let i=0;i<D;i++)is[j][i]=cs[j][1]*b[i];}
for(let k=2;k<=M;k++){action(b,z);for(let i=0;i<D;i++)z[i]=2*z[i]-a[i];for(let j=0;j<times.length;j++){let f=cs[j][k],dest=k%2?is[j]:rs[j];if(Math.abs(f)<1e-15)continue;for(let i=0;i<D;i++)dest[i]+=f*z[i];}[a,b,z]=[b,z,a];}
let rows=[],maxErr=0;for(let j=0;j<times.length;j++){let norm=0,v=Array(6).fill(0),multi=0;for(let i=0;i<D;i++){let p=rs[j][i]**2+is[j][i]**2;norm+=p;for(let k=0;k<6;k++)v[k]+=p*g.obs[i][k];if(g.obs[i][0]+g.obs[i][1]>=4)multi+=p;}maxErr=Math.max(maxErr,Math.abs(norm-1));rows.push({t:times[j],v,norm,multi});}
let end=times.length-1;
function reverseComponent(src,real){let a=src.slice(),b=new Float64Array(D),z=new Float64Array(D),r=src.map(x=>x*cs[end][0]),i=new Float64Array(D);action(a,b);for(let j=0;j<D;j++)i[j]=-cs[end][1]*b[j];for(let k=2;k<=M;k++){action(b,z);for(let j=0;j<D;j++)z[j]=2*z[j]-a[j];let f=cs[end][k],dest=k%2?i:r;if(k%2)f=-f;if(Math.abs(f)>=1e-15)for(let j=0;j<D;j++)dest[j]+=f*z[j];[a,b,z]=[b,z,a];}return [r,i];}
let [rr,ri]=reverseComponent(rs[end],true),[ir,ii]=reverseComponent(is[end],false);let inverseError=0;for(let i=0;i<D;i++)inverseError+=(rr[i]-ii[i]-(i===0?1:0))**2+(ri[i]+ir[i])**2;inverseError=Math.sqrt(inverseError);
if(maxErr>1e-8||inverseError>1e-8)throw Error('norm or inverse');
let late=rows.filter(r=>r.t>=tmax/2),mean=Array.from({length:6},(_,i)=>late.reduce((s,r)=>s+r.v[i],0)/late.length);
return {...g,adj:undefined,obs:undefined,rows,mean,maxErr,inverseError,M,Q};
}

return [cheb(graph(6,'seed'),12,1),cheb(graph(8,'seed'),12,1),cheb(graph(8,'blank'),12,1),cheb(graph(10,'seed'),8,2)];
}
console.log(JSON.stringify({rail:run(),desc:runDesc(),grammar:grammar(),minimal:minimal()},null,2));
