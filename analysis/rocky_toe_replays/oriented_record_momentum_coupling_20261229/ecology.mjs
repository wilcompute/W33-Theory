function run(){
const L=3,geneCount=1<<L;
function bits(g,j){return 1+((g>>j)&1);}
function weight(a,env){if(a===0)return 0;return a===env?1:2;}
function single(g,cap,env=1){
let a=Array.from({length:L},(_,j)=>bits(g,j)),cost=s=>{let k=0,w=0;for(let j=0;j<L;j++)if((s>>j)&1){k++;w+=weight(a[j],env);}return (L-k)*w;};
let list=[0],id=new Map([[0,0]]),adj=[],capture=[];for(let z=0;z<list.length;z++){let s=list[z],row=[];for(let j=0;j<L;j++){let t=s^(1<<j);if(cost(t)>cap)continue;let k=id.get(t);if(k===undefined){k=list.length;id.set(t,k);list.push(t);}row.push(k);}adj[z]=row;capture[z]=s===geneCount-1?g:-1;}return {adj,capture,states:list.length};}
function collision(g,h,cap,env=1){
let types=Array.from({length:L},(_,j)=>{let l=bits(g,j),r=bits(h,j);function W(s){let a=[l,s[0],s[1],s[2],r],w=0;for(let i=0;i<4;i++)w+=a[i]!==a[i+1];return w;}
let list=[[0,0,0]],id=new Map([['0,0,0',0]]),adj=[];for(let z=0;z<list.length;z++){let s=list[z],row=[];for(let i=0;i<3;i++)for(let a of s[i]===0?[1,2]:[0]){let x=s.slice();x[i]=a;if(W(x)!==2)continue;let key=x.join(),k=id.get(key);if(k===undefined){k=list.length;id.set(key,k);list.push(x);}row.push([k,i]);}adj[z]=row;}return {list,adj,W};});
let init=Array(L).fill(0),list=[{s:init,p:1}],id=new Map([[init.join()+':1',0]]),adj=[],capture=[];
const cost=s=>{let v=0;for(let i=0;i<3;i++){let k=0,w=0;for(let j=0;j<L;j++){let a=types[j].list[s[j]][i];if(a){k++;w+=weight(a,env);}}v+=(L-k)*w;}return v;};
for(let z=0;z<list.length;z++){let {s,p}=list[z],S=cost(s),row=[];function add(x,q){if(cost(x)>cap)return;let key=x.join()+':'+q,j=id.get(key);if(j===undefined){j=list.length;id.set(key,j);list.push({s:x,p:q});}row.push(j);}
for(let j=0;j<L;j++)for(let [k,i] of types[j].adj[s[j]]){let x=s.slice();x[j]=k;if(cost(x)!==S&&p!==i)continue;add(x,p);}
for(let d of [-1,1])if(p+d>=0&&p+d<=2)add(s,p+d);
let out=0,eligible=true;for(let j=0;j<L;j++){let a=types[j].list[s[j]],m=a[1];if(!m){eligible=false;break;}let b=a.slice();b[1]=0;if(types[j].W(b)!==types[j].W(a)){eligible=false;break;}out|=(m-1)<<j;}capture[z]=eligible?out:-1;adj[z]=row;}
for(let i=0;i<adj.length;i++)for(let j of adj[i])if(!adj[j].includes(i))throw Error('inverse');
return {adj,capture,states:list.length};
}
function kernel(g,T=20){let n=g.states,rate=1+Math.max(...g.adj.map(r=>r.length)),mu=rate*T,K=Math.ceil(mu+14*Math.sqrt(mu)+30),a=new Float64Array(n+geneCount),b=new Float64Array(a.length),result=new Float64Array(a.length),w=Math.exp(-mu);a[0]=1;result[0]=w;
for(let k=1;k<=K;k++){b.fill(0);for(let i=0;i<n;i++){let q=a[i]/rate;if(q===0)continue;let c=g.capture[i],r=g.adj[i];for(let j of r)b[j]+=q;if(c>=0)b[n+c]+=q;b[i]+=q*(rate-r.length-(c>=0?1:0));}for(let i=n;i<a.length;i++)b[i]+=a[i];[a,b]=[b,a];w*=mu/k;for(let i=0;i<a.length;i++)result[i]+=a[i]*w;}
let prob=Array.from(result.slice(n)),mass=result.reduce((s,x)=>s+x,0);if(Math.abs(mass-1)>1e-10)throw Error('mass');return {prob,success:prob.reduce((s,x)=>s+x,0),states:n,mass};}
function barrier(g,env=1){let w=Array.from({length:L},(_,j)=>weight(bits(g,j),env)).sort((a,b)=>a-b),s=0,b=0;for(let k=1;k<=L;k++){s+=w[k-1];b=Math.max(b,(L-k)*s);}return b;}
let singles=[];for(let env of [1,2])for(let g=0;g<geneCount;g++)for(let cap of [2,3,4,8])singles.push({env,g,cap,barrier:barrier(g,env),...kernel(single(g,cap,env),10)});
let collisions=[];for(let cap of [2,4,6,8,10,12])for(let env of [1,2]){let a=3,b=5;collisions.push({env,a,b,cap,...kernel(collision(a,b,cap,env),20)});}
return {singles,collisions};
}
function single20(){
const L=3,geneCount=1<<L;
function bits(g,j){return 1+((g>>j)&1);}
function weight(a,env){if(a===0)return 0;return env===0||a===env?1:2;}
function single(g,cap,env=1){
let a=Array.from({length:L},(_,j)=>bits(g,j)),cost=s=>{let k=0,w=0;for(let j=0;j<L;j++)if((s>>j)&1){k++;w+=weight(a[j],env);}return (L-k)*w;};
let list=[0],id=new Map([[0,0]]),adj=[],capture=[];for(let z=0;z<list.length;z++){let s=list[z],row=[];for(let j=0;j<L;j++){let t=s^(1<<j);if(cost(t)>cap)continue;let k=id.get(t);if(k===undefined){k=list.length;id.set(t,k);list.push(t);}row.push(k);}adj[z]=row;capture[z]=s===geneCount-1?g:-1;}return {adj,capture,states:list.length};}
function collision(g,h,cap,env=1){
let types=Array.from({length:L},(_,j)=>{let l=bits(g,j),r=bits(h,j);function W(s){let a=[l,s[0],s[1],s[2],r],w=0;for(let i=0;i<4;i++)w+=a[i]!==a[i+1];return w;}
let list=[[0,0,0]],id=new Map([['0,0,0',0]]),adj=[];for(let z=0;z<list.length;z++){let s=list[z],row=[];for(let i=0;i<3;i++)for(let a of s[i]===0?[1,2]:[0]){let x=s.slice();x[i]=a;if(W(x)!==2)continue;let key=x.join(),k=id.get(key);if(k===undefined){k=list.length;id.set(key,k);list.push(x);}row.push([k,i]);}adj[z]=row;}return {list,adj,W};});
let init=Array(L).fill(0),list=[{s:init,p:1}],id=new Map([[init.join()+':1',0]]),adj=[],capture=[];
const cost=s=>{let v=0;for(let i=0;i<3;i++){let k=0,w=0;for(let j=0;j<L;j++){let a=types[j].list[s[j]][i];if(a){k++;w+=weight(a,env);}}v+=(L-k)*w;}return v;};
for(let z=0;z<list.length;z++){let {s,p}=list[z],S=cost(s),row=[];function add(x,q){if(cost(x)>cap)return;let key=x.join()+':'+q,j=id.get(key);if(j===undefined){j=list.length;id.set(key,j);list.push({s:x,p:q});}row.push(j);}
for(let j=0;j<L;j++)for(let [k,i] of types[j].adj[s[j]]){let x=s.slice();x[j]=k;if(cost(x)!==S&&p!==i)continue;add(x,p);}
for(let d of [-1,1])if(p+d>=0&&p+d<=2)add(s,p+d);
let out=0,eligible=true;for(let j=0;j<L;j++){let a=types[j].list[s[j]],m=a[1];if(!m){eligible=false;break;}let b=a.slice();b[1]=0;if(types[j].W(b)!==types[j].W(a)){eligible=false;break;}out|=(m-1)<<j;}capture[z]=eligible?out:-1;adj[z]=row;}
for(let i=0;i<adj.length;i++)for(let j of adj[i])if(!adj[j].includes(i))throw Error('inverse');
return {adj,capture,states:list.length};
}
function kernel(g,T=20){let n=g.states,rate=1+Math.max(...g.adj.map(r=>r.length)),mu=rate*T,K=Math.ceil(mu+14*Math.sqrt(mu)+30),a=new Float64Array(n+geneCount),b=new Float64Array(a.length),result=new Float64Array(a.length),w=Math.exp(-mu);a[0]=1;result[0]=w;
for(let k=1;k<=K;k++){b.fill(0);for(let i=0;i<n;i++){let q=a[i]/rate;if(q===0)continue;let c=g.capture[i],r=g.adj[i];for(let j of r)b[j]+=q;if(c>=0)b[n+c]+=q;b[i]+=q*(rate-r.length-(c>=0?1:0));}for(let i=n;i<a.length;i++)b[i]+=a[i];[a,b]=[b,a];w*=mu/k;for(let i=0;i<a.length;i++)result[i]+=a[i]*w;}
let prob=Array.from(result.slice(n)),mass=result.reduce((s,x)=>s+x,0);if(Math.abs(mass-1)>1e-10)throw Error('mass');return {prob,success:prob.reduce((s,x)=>s+x,0),states:n,mass};}
function barrier(g,env=1){let w=Array.from({length:L},(_,j)=>weight(bits(g,j),env)).sort((a,b)=>a-b),s=0,b=0;for(let k=1;k<=L;k++){s+=w[k-1];b=Math.max(b,(L-k)*s);}return b;}
let out=[];for(let env of [0,1,2])for(let g=0;g<8;g++)for(let cap of [2,8])out.push({env,g,cap,barrier:barrier(g,env),...kernel(single(g,cap,env),20)});return out;}
function coherent(){
const L=3,geneCount=1<<L;
function bits(g,j){return 1+((g>>j)&1);}
function weight(a,env){if(a===0)return 0;return a===env?1:2;}
function single(g,cap,env=1){
let a=Array.from({length:L},(_,j)=>bits(g,j)),cost=s=>{let k=0,w=0;for(let j=0;j<L;j++)if((s>>j)&1){k++;w+=weight(a[j],env);}return (L-k)*w;};
let list=[0],id=new Map([[0,0]]),adj=[],capture=[];for(let z=0;z<list.length;z++){let s=list[z],row=[];for(let j=0;j<L;j++){let t=s^(1<<j);if(cost(t)>cap)continue;let k=id.get(t);if(k===undefined){k=list.length;id.set(t,k);list.push(t);}row.push(k);}adj[z]=row;capture[z]=s===geneCount-1?g:-1;}return {adj,capture,states:list.length};}
function collision(g,h,cap,env=1){
let types=Array.from({length:L},(_,j)=>{let l=bits(g,j),r=bits(h,j);function W(s){let a=[l,s[0],s[1],s[2],r],w=0;for(let i=0;i<4;i++)w+=a[i]!==a[i+1];return w;}
let list=[[0,0,0]],id=new Map([['0,0,0',0]]),adj=[];for(let z=0;z<list.length;z++){let s=list[z],row=[];for(let i=0;i<3;i++)for(let a of s[i]===0?[1,2]:[0]){let x=s.slice();x[i]=a;if(W(x)!==2)continue;let key=x.join(),k=id.get(key);if(k===undefined){k=list.length;id.set(key,k);list.push(x);}row.push([k,i]);}adj[z]=row;}return {list,adj,W};});
let init=Array(L).fill(0),list=[{s:init,p:1}],id=new Map([[init.join()+':1',0]]),adj=[],capture=[];
const cost=s=>{let v=0;for(let i=0;i<3;i++){let k=0,w=0;for(let j=0;j<L;j++){let a=types[j].list[s[j]][i];if(a){k++;w+=weight(a,env);}}v+=(L-k)*w;}return v;};
for(let z=0;z<list.length;z++){let {s,p}=list[z],S=cost(s),row=[];function add(x,q){if(cost(x)>cap)return;let key=x.join()+':'+q,j=id.get(key);if(j===undefined){j=list.length;id.set(key,j);list.push({s:x,p:q});}row.push(j);}
for(let j=0;j<L;j++)for(let [k,i] of types[j].adj[s[j]]){let x=s.slice();x[j]=k;if(cost(x)!==S&&p!==i)continue;add(x,p);}
for(let d of [-1,1])if(p+d>=0&&p+d<=2)add(s,p+d);
let out=0,eligible=true;for(let j=0;j<L;j++){let a=types[j].list[s[j]],m=a[1];if(!m){eligible=false;break;}let b=a.slice();b[1]=0;if(types[j].W(b)!==types[j].W(a)){eligible=false;break;}out|=(m-1)<<j;}capture[z]=eligible?out:-1;adj[z]=row;}
for(let i=0;i<adj.length;i++)for(let j of adj[i])if(!adj[j].includes(i))throw Error('inverse');
return {adj,capture,states:list.length};
}
function kernel(g,T=20){let n=g.states,rate=1+Math.max(...g.adj.map(r=>r.length)),mu=rate*T,K=Math.ceil(mu+14*Math.sqrt(mu)+30),a=new Float64Array(n+geneCount),b=new Float64Array(a.length),result=new Float64Array(a.length),w=Math.exp(-mu);a[0]=1;result[0]=w;
for(let k=1;k<=K;k++){b.fill(0);for(let i=0;i<n;i++){let q=a[i]/rate;if(q===0)continue;let c=g.capture[i],r=g.adj[i];for(let j of r)b[j]+=q;if(c>=0)b[n+c]+=q;b[i]+=q*(rate-r.length-(c>=0?1:0));}for(let i=n;i<a.length;i++)b[i]+=a[i];[a,b]=[b,a];w*=mu/k;for(let i=0;i<a.length;i++)result[i]+=a[i]*w;}
let prob=Array.from(result.slice(n)),mass=result.reduce((s,x)=>s+x,0);if(Math.abs(mass-1)>1e-10)throw Error('mass');return {prob,success:prob.reduce((s,x)=>s+x,0),states:n,mass};}
function barrier(g,env=1){let w=Array.from({length:L},(_,j)=>weight(bits(g,j),env)).sort((a,b)=>a-b),s=0,b=0;for(let k=1;k<=L;k++){s+=w[k-1];b=Math.max(b,(L-k)*s);}return b;}

function evol(g,tmax=20,dt=.05){let n=g.states,re=new Float64Array(n),im=new Float64Array(n);re[0]=1;function action(a){let b=new Float64Array(n);for(let i=0;i<n;i++)for(let j of g.adj[i])b[i]+=a[j];return b;}
function step(sign){let a=re.slice(),b=im.slice();for(let k=1;k<=14;k++){let x=action(b),y=action(a);for(let i=0;i<n;i++){x[i]*=sign*dt/k;y[i]*=-sign*dt/k;re[i]+=x[i];im[i]+=y[i];}a=x;b=y;}}
let rows=[],err=0;for(let k=0;k<=Math.round(tmax/dt);k++){if(k%10===0){let p=Array(geneCount).fill(0),norm=0;for(let i=0;i<n;i++){let q=re[i]**2+im[i]**2;norm+=q;if(g.capture[i]>=0)p[g.capture[i]]+=q;}err=Math.max(err,Math.abs(norm-1));rows.push({t:k*dt,p,norm});}if(k<Math.round(tmax/dt))step(1);}for(let k=0;k<Math.round(tmax/dt);k++)step(-1);let inv=0;for(let i=0;i<n;i++)inv+=(re[i]-(i===0?1:0))**2+im[i]**2;inv=Math.sqrt(inv);if(err>1e-9||inv>1e-9)throw Error('coherent');return {states:n,rows,err,inv};}
let out=[];for(let [a,b,cap] of [[3,5,2],[3,5,8],[1,-1,2],[3,-1,2]]){let g=b<0?single(a,cap):collision(a,b,cap);let o=evol(g);out.push({a,b,cap,...o,maxG1:Math.max(...o.rows.map(r=>r.p[1])),maxAny:Math.max(...o.rows.map(r=>r.p.reduce((s,x)=>s+x,0)))});}return out;}
function population(){
const L=3,geneCount=1<<L;
function bits(g,j){return 1+((g>>j)&1);}
function weight(a,env){if(a===0)return 0;return env===0||a===env?1:2;}
function single(g,cap,env=1){
let a=Array.from({length:L},(_,j)=>bits(g,j)),cost=s=>{let k=0,w=0;for(let j=0;j<L;j++)if((s>>j)&1){k++;w+=weight(a[j],env);}return (L-k)*w;};
let list=[0],id=new Map([[0,0]]),adj=[],capture=[];for(let z=0;z<list.length;z++){let s=list[z],row=[];for(let j=0;j<L;j++){let t=s^(1<<j);if(cost(t)>cap)continue;let k=id.get(t);if(k===undefined){k=list.length;id.set(t,k);list.push(t);}row.push(k);}adj[z]=row;capture[z]=s===geneCount-1?g:-1;}return {adj,capture,states:list.length};}
function collision(g,h,cap,env=1){
let types=Array.from({length:L},(_,j)=>{let l=bits(g,j),r=bits(h,j);function W(s){let a=[l,s[0],s[1],s[2],r],w=0;for(let i=0;i<4;i++)w+=a[i]!==a[i+1];return w;}
let list=[[0,0,0]],id=new Map([['0,0,0',0]]),adj=[];for(let z=0;z<list.length;z++){let s=list[z],row=[];for(let i=0;i<3;i++)for(let a of s[i]===0?[1,2]:[0]){let x=s.slice();x[i]=a;if(W(x)!==2)continue;let key=x.join(),k=id.get(key);if(k===undefined){k=list.length;id.set(key,k);list.push(x);}row.push([k,i]);}adj[z]=row;}return {list,adj,W};});
let init=Array(L).fill(0),list=[{s:init,p:1}],id=new Map([[init.join()+':1',0]]),adj=[],capture=[];
const cost=s=>{let v=0;for(let i=0;i<3;i++){let k=0,w=0;for(let j=0;j<L;j++){let a=types[j].list[s[j]][i];if(a){k++;w+=weight(a,env);}}v+=(L-k)*w;}return v;};
for(let z=0;z<list.length;z++){let {s,p}=list[z],S=cost(s),row=[];function add(x,q){if(cost(x)>cap)return;let key=x.join()+':'+q,j=id.get(key);if(j===undefined){j=list.length;id.set(key,j);list.push({s:x,p:q});}row.push(j);}
for(let j=0;j<L;j++)for(let [k,i] of types[j].adj[s[j]]){let x=s.slice();x[j]=k;if(cost(x)!==S&&p!==i)continue;add(x,p);}
for(let d of [-1,1])if(p+d>=0&&p+d<=2)add(s,p+d);
let out=0,eligible=true;for(let j=0;j<L;j++){let a=types[j].list[s[j]],m=a[1];if(!m){eligible=false;break;}let b=a.slice();b[1]=0;if(types[j].W(b)!==types[j].W(a)){eligible=false;break;}out|=(m-1)<<j;}capture[z]=eligible?out:-1;adj[z]=row;}
for(let i=0;i<adj.length;i++)for(let j of adj[i])if(!adj[j].includes(i))throw Error('inverse');
return {adj,capture,states:list.length};
}
function kernel(g,T=20){let n=g.states,rate=1+Math.max(...g.adj.map(r=>r.length)),mu=rate*T,K=Math.ceil(mu+14*Math.sqrt(mu)+30),a=new Float64Array(n+geneCount),b=new Float64Array(a.length),result=new Float64Array(a.length),w=Math.exp(-mu);a[0]=1;result[0]=w;
for(let k=1;k<=K;k++){b.fill(0);for(let i=0;i<n;i++){let q=a[i]/rate;if(q===0)continue;let c=g.capture[i],r=g.adj[i];for(let j of r)b[j]+=q;if(c>=0)b[n+c]+=q;b[i]+=q*(rate-r.length-(c>=0?1:0));}for(let i=n;i<a.length;i++)b[i]+=a[i];[a,b]=[b,a];w*=mu/k;for(let i=0;i<a.length;i++)result[i]+=a[i]*w;}
let prob=Array.from(result.slice(n)),mass=result.reduce((s,x)=>s+x,0);if(Math.abs(mass-1)>1e-10)throw Error('mass');return {prob,success:prob.reduce((s,x)=>s+x,0),states:n,mass};}
function barrier(g,env=1){let w=Array.from({length:L},(_,j)=>weight(bits(g,j),env)).sort((a,b)=>a-b),s=0,b=0;for(let k=1;k<=L;k++){s+=w[k-1];b=Math.max(b,(L-k)*s);}return b;}

const cache=new Map();
function get(g,h,cap,env){
if(h<0){let key='s:'+g+':'+cap+':'+env;if(!cache.has(key))cache.set(key,kernel(single(g,cap,env),20));return cache.get(key).prob;}
let order=Array.from({length:L},(_,i)=>i).sort((i,j)=>(2*((g>>i)&1)+((h>>i)&1))-(2*((g>>j)&1)+((h>>j)&1)));let a=0,b=0;for(let j=0;j<L;j++){a|=((g>>order[j])&1)<<j;b|=((h>>order[j])&1)<<j;}let key='c:'+a+':'+b+':'+cap+':'+env;if(!cache.has(key))cache.set(key,kernel(collision(a,b,cap,env),20));let p=Array(geneCount).fill(0),q=cache.get(key).prob;for(let k=0;k<geneCount;k++){let out=0;for(let j=0;j<L;j++)out|=((k>>j)&1)<<order[j];p[out]=q[k];}return p;
}
const N=48,T=180,seedCount=64;
function rng(s){return ()=>{s=(Math.imul(1664525,s)+1013904223)>>>0;return s/2**32;};}
let results={},raw={};
for(let mode of ['mixed','low','high','equal','singleOnly','finite','reverse']){
 let all=[];
 for(let seed=1;seed<=seedCount;seed++){
 let r=rng(seed),x=Array(N).fill(-1),tag=Array(N).fill(false);
 for(let i=0;i<N;i+=2)x[i]=(i%4===0?3:5);
 let stats={attempts:0,high:0,precursor:0,budgetEnergy:0,births:0,deaths:0,founders:0,taggedSingle:0,taggedSingleLow:0,novelBirths:0,firstFounder:-1};let rows=[];
 function measure(t){let count=Array(geneCount).fill(0),tags=0;for(let i=0;i<N;i++)if(x[i]>=0){count[x[i]]++;tags+=+tag[i];}return {t,count,tags,...stats};}
 for(let t=0;t<=T;t++){
 if([0,10,30,60,120,180].includes(t))rows.push(measure(t));if(t===T)break;
 for(let e=0;e<N;e++){
 let i=Math.floor(r()*N),d=r(),rc=r(),u=r(),v=r();if(x[i]>=0){if(d<.035){x[i]=-1;tag[i]=false;stats.deaths++;}continue;}
 let il=(i+N-1)%N,ir=(i+1)%N,a=x[il],b=x[ir];if(a<0&&b<0)continue;
 if(mode==='finite'&&stats.attempts>=200)continue;
 let cap=mode==='low'?2:mode==='high'?8:rc<.15?8:2,env=mode==='equal'?0:mode==='reverse'?2:1;
 if(mode==='singleOnly'&&a>=0&&b>=0){if(v<.5){b=-1;}else{a=b;b=-1;il=ir;}}
 if(a<0){a=b;b=-1;il=ir;}
 const both=b>=0;
 stats.attempts++;stats.high+=cap===8;stats.precursor+=L*(both?3:1);stats.budgetEnergy+=cap;
 let probs=get(a,b,cap,env),g=-1;for(let k=0;k<geneCount;k++){u-=probs[k];if(u<0){g=k;break;}}if(g<0)continue;
 x[i]=g;stats.births++;if(g!==a&&g!==b)stats.novelBirths++;
 let direct=both&&g===1&&((a===3&&b===5)||(a===5&&b===3));
 if(direct){stats.founders++;if(stats.firstFounder<0)stats.firstFounder=t;}
 if(!both&&tag[il]&&g===a){stats.taggedSingle++;if(cap===2)stats.taggedSingleLow++;}
 tag[i]=g===1&&(direct||(!both&&g===a&&tag[il]));
 }}
 all.push(rows);
 }
 raw[mode]=all;results[mode]=[0,10,30,60,120,180].map((t,i)=>{let a=all.map(s=>s[i]),mean=k=>a.reduce((z,s)=>z+s[k],0)/a.length;return {t,count:Array.from({length:geneCount},(_,g)=>a.reduce((z,s)=>z+s.count[g],0)/a.length),tags:mean('tags'),attempts:mean('attempts'),high:mean('high'),precursor:mean('precursor'),budgetEnergy:mean('budgetEnergy'),births:mean('births'),deaths:mean('deaths'),founders:mean('founders'),taggedSingle:mean('taggedSingle'),taggedSingleLow:mean('taggedSingleLow'),novelBirths:mean('novelBirths'),runsFounder:a.filter(s=>s.firstFounder>=0).length};});
}
return {results,raw,cacheSize:cache.size};
}
console.log(JSON.stringify({kernels:run(),single20:single20(),coherent:coherent(),population:population()},null,2));
