function run(){
function compositions(N,L){let a=[],x=Array(N+1).fill(0);function rec(i,m){if(i===N){x[i]=m;a.push(x.slice());return;}for(let k=0;k<=m;k++){x[i]=k;rec(i+1,m-k);}}rec(0,L);return a;}
function sync(a){let s=0;for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++)s+=a[i]*a[j]*(j-i);return s;}
function graph(N,L,U,packet=false,cap=0,mobile=true,start=0){
let a0=Array(N+1).fill(0);a0[start]=L;let p0=1;let list=[{a:a0,p:packet?p0:0}],id=new Map([[a0.join()+':'+(packet?p0:0),0]]),adj=[],obs=[],E0=0;
for(let z=0;z<list.length;z++){let {a,p}=list[z],row=[],S=sync(a);function add(b,q,w){let E=sync(b);if(packet&&E>cap)return;let key=b.join()+':'+q,j=id.get(key);if(j===undefined){j=list.length;id.set(key,j);list.push({a:b,p:q});}row.push([j,w]);}
for(let h=0;h<=N;h++)if(a[h])for(let d of [-1,1]){let k=h+d;if(k<0||k>N)continue;let b=a.slice();b[h]--;b[k]++;let E=sync(b),site=Math.max(h,k);if(packet&&E!==S&&p!==site)continue;add(b,p,Math.sqrt(a[h]*(a[k]+1)));}
if(packet&&mobile)for(let d of [-1,1])if(p+d>=1&&p+d<=N)add(a,p+d,1);
if(!packet&&U*S!==0)row.push([z,U*S]);adj[z]=row;
let min=a.findIndex(x=>x>0),max=a.length-1-a.slice().reverse().findIndex(x=>x>0);
obs[z]={min,max,cluster:min===max,S,p,full:min===N};
}
for(let i=0;i<adj.length;i++)for(let [j,w] of adj[i])if(!adj[j].some(([k,v])=>k===i&&Math.abs(v-w)<1e-12))throw Error('symmetry');
return {N,L,U,packet,cap,mobile,start,states:list.length,adj,obs};
}
function eig(g){let n=g.states,A=Array.from({length:n},()=>new Float64Array(n)),V=Array.from({length:n},(_,i)=>{let a=new Float64Array(n);a[i]=1;return a;});
for(let i=0;i<n;i++)for(let [j,w] of g.adj[i])A[i][j]+=w;
let scale=Math.max(...A.map(a=>a.reduce((s,x)=>s+Math.abs(x),0))),max=Infinity,sweeps=0;
for(;sweeps<60;sweeps++){max=0;for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){let apq=A[p][q];max=Math.max(max,Math.abs(apq));if(Math.abs(apq)<1e-13*Math.max(1,scale))continue;let tau=(A[q][q]-A[p][p])/(2*apq),t=(tau>=0?1:-1)/(Math.abs(tau)+Math.sqrt(1+tau*tau)),c=1/Math.sqrt(1+t*t),s=t*c,app=A[p][p],aqq=A[q][q];A[p][p]=app-t*apq;A[q][q]=aqq+t*apq;A[p][q]=A[q][p]=0;for(let k=0;k<n;k++){if(k!==p&&k!==q){let x=A[k][p],y=A[k][q];A[k][p]=A[p][k]=c*x-s*y;A[k][q]=A[q][k]=s*x+c*y;}let x=V[k][p],y=V[k][q];V[k][p]=c*x-s*y;V[k][q]=s*x+c*y;}}
if(max<1e-12*Math.max(1,scale))break;}
if(sweeps===60)throw Error('eig convergence');
let order=Array.from({length:n},(_,i)=>i).sort((a,b)=>A[a][a]-A[b][b]),ev=order.map(i=>A[i][i]);
let res=0,orth=0;for(let j=0;j<n;j++){for(let i=0;i<n;i++){let x=g.adj[i].reduce((s,[k,w])=>s+w*V[k][j],0)-A[j][j]*V[i][j];res=Math.max(res,Math.abs(x));}for(let k=0;k<n;k++){let x=0;for(let i=0;i<n;i++)x+=V[i][j]*V[i][k];orth=Math.max(orth,Math.abs(x-(j===k?1:0)));}}
if(res>1e-7||orth>1e-9)throw Error('eig residual');
return {A,V,ev,order,res,orth};}
function measure(g,e,t){let n=g.states,a=new Float64Array(n),b=new Float64Array(n);for(let j=0;j<n;j++){let x=e.V[0][j],phase=(e.A[j][j]-e.ev[0])*t,c=x*Math.cos(phase),s=-x*Math.sin(phase);for(let i=0;i<n;i++){a[i]+=e.V[i][j]*c;b[i]+=e.V[i][j]*s;}}let out={t,norm:0,min:0,max:0,cluster:0,full:0,S:0,stay:0};for(let i=0;i<n;i++){let p=a[i]**2+b[i]**2,o=g.obs[i];out.norm+=p;out.min+=p*o.min;out.max+=p*o.max;out.cluster+=p*o.cluster;out.full+=p*o.full;out.S+=p*o.S;if(o.min===g.start&&o.max===g.start)out.stay+=p;}return out;}
function Jeff(L,U){let fac=1;for(let k=1;k<L;k++)fac*=k;return L/(fac*U**(L-1));}
let patch=[];for(let L of [2,3,4,5,6])for(let U of [3,6,12]){let g=graph(1,L,U),e=eig(g),gap=e.ev[1]-e.ev[0],J=Jeff(L,U),m=measure(g,e,Math.PI/gap);patch.push({L,U,states:g.states,gap,Jeff:J,ratio:gap/(2*J),time:Math.PI/gap,full:m.full,cluster:m.cluster,res:e.res,orth:e.orth});}
let chain=[];for(let [N,L,U,start] of [[4,2,0,0],[4,4,0,0],[4,2,6,0],[4,3,6,0],[4,4,6,0],[4,5,6,0],[4,3,6,2],[4,4,6,2],[4,5,6,2],[4,4,12,0],[4,4,12,2]]){
let g=graph(N,L,U,false,0,false,start),e=eig(g),J=U===0?1:Jeff(L,U),rows=[];for(let k=0;k<=100;k++)rows.push(measure(g,e,k*.1/J));
let mean=key=>rows.reduce((s,r)=>s+r[key],0)/rows.length;chain.push({N,L,U,start,states:g.states,J,res:e.res,orth:e.orth,meanMin:mean('min'),meanCluster:mean('cluster'),meanSpread:mean('max')-mean('min'),maxFull:Math.max(...rows.map(r=>r.full)),maxMin:Math.max(...rows.map(r=>r.min)),meanStay:mean('stay'),rows});}
let packet=[];for(let L of [3,4,5,6]){let cap=Math.floor(L*L/4);for(let C of [cap-1,cap]){let g=graph(1,L,0,true,C,false),e=eig(g);packet.push({N:1,L,cap:C,mobile:false,states:g.states,at:measure(g,e,Math.PI/2),res:e.res,orth:e.orth});}}
for(let L of [3,4,5]){let cap=Math.floor(L*L/4);for(let mobile of [false,true]){let g=graph(4,L,0,true,cap,mobile),e=eig(g),rows=[];for(let k=0;k<=120;k++)rows.push(measure(g,e,k*.2));packet.push({N:4,L,cap,mobile,states:g.states,maxMin:Math.max(...rows.map(r=>r.min)),maxFull:Math.max(...rows.map(r=>r.full)),meanMin:rows.reduce((s,r)=>s+r.min,0)/rows.length,meanCluster:rows.reduce((s,r)=>s+r.cluster,0)/rows.length,res:e.res,orth:e.orth,rows});}}
return {patch,chain,packet};}
function recombine(){
function graph(N,L,cap,mobile=true){
let types=[];for(let a=0;a<N;a++)for(let b=0;b<N-a;b++)types.push([a,b]);let T=types.length,idx=new Map(types.map((x,i)=>[x.join(),i])),moves=types.map(([a,b])=>{let out=[];for(let [x,y] of [[a+1,b],[a-1,b],[a,b+1],[a,b-1]]){let j=idx.get([x,y].join());if(j!==undefined){let site=x!==a?Math.max(a,x):N-Math.max(b,y)+1;out.push([j,site]);}}return out;});
let data=new Map();function obs(v){let key=v.join(),o=data.get(key);if(o)return o;let S=0,full=0,ch=0,pureA=0,pureB=0;for(let site=1;site<=N;site++){let A=0,B=0;for(let j=0;j<T;j++){let [a,b]=types[j];if(site<=a)A+=v[j];else if(site>N-b)B+=v[j];}let k=A+B;S+=k*(L-k);if(k===L){full++;if(A&&B)ch++;else if(A) pureA++;else pureB++;}}o={S,full,ch,pureA,pureB};data.set(key,o);return o;}
let v0=Array(T).fill(0);v0[idx.get('0,0')]=L;let list=[{v:v0,p:1}],ids=new Map([[v0.join()+':1',0]]),adj=[],ob=[];
for(let n=0;n<list.length;n++){let {v,p}=list[n],o=obs(v),row=[];function add(w,q,amp){let u=obs(w);if(u.S>cap)return;let key=w.join()+':'+q,j=ids.get(key);if(j===undefined){j=list.length;ids.set(key,j);list.push({v:w,p:q});}row.push([j,amp]);}
for(let j=0;j<T;j++)if(v[j])for(let [k,site] of moves[j]){let w=v.slice();w[j]--;w[k]++;if(obs(w).S!==o.S&&site!==p)continue;add(w,p,Math.sqrt(v[j]*(v[k]+1)));}
if(mobile)for(let d of [-1,1])if(p+d>=1&&p+d<=N)add(v,p+d,1);
adj[n]=row;ob[n]=o;}
for(let i=0;i<adj.length;i++)for(let [j,w] of adj[i])if(!adj[j].some(([k,u])=>k===i&&Math.abs(u-w)<1e-12))throw Error('symmetry');
return {N,L,cap,states:list.length,anyCh:ob.some(o=>o.ch>0),anyFull:ob.some(o=>o.full>0),minChEnergy:Math.min(Infinity,...ob.filter(o=>o.ch).map(o=>o.S)),adj,ob};
}
let counts=[];for(let L=2;L<=14;L++){let copy=Math.floor(L*L/4),lower=2*(L-1),first=null,checks=[];for(let cap=Math.max(copy,lower);cap<=Math.max(copy,3*(L-1))+2;cap++){let g=graph(3,L,cap);checks.push({cap,states:g.states,ch:g.anyCh});if(g.anyCh){first=cap;break;}}let low=graph(3,L,copy);counts.push({L,copy,lower,first,atCopy:low.anyCh,statesCopy:low.states,checks});}
return counts;}
function recombQuantum(){
function graph(N,L,cap,mobile=true){
let types=[];for(let a=0;a<N;a++)for(let b=0;b<N-a;b++)types.push([a,b]);let T=types.length,idx=new Map(types.map((x,i)=>[x.join(),i])),moves=types.map(([a,b])=>{let out=[];for(let [x,y] of [[a+1,b],[a-1,b],[a,b+1],[a,b-1]]){let j=idx.get([x,y].join());if(j!==undefined){let site=x!==a?Math.max(a,x):N-Math.max(b,y)+1;out.push([j,site]);}}return out;});
let data=new Map();function obs(v){let key=v.join(),o=data.get(key);if(o)return o;let S=0,full=0,ch=0,pureA=0,pureB=0,mix=0;for(let site=1;site<=N;site++){let A=0,B=0;for(let j=0;j<T;j++){let [a,b]=types[j];if(site<=a)A+=v[j];else if(site>N-b)B+=v[j];}let k=A+B;S+=k*(L-k);if(k===L){full++;if(A&&B){ch++;mix=Math.min(A,B);}else if(A) pureA++;else pureB++;}}o={S,full,ch,pureA,pureB,mix};data.set(key,o);return o;}
let v0=Array(T).fill(0);v0[idx.get('0,0')]=L;let list=[{v:v0,p:1}],ids=new Map([[v0.join()+':1',0]]),adj=[],ob=[];
for(let n=0;n<list.length;n++){let {v,p}=list[n],o=obs(v),row=[];function add(w,q,amp){let u=obs(w);if(u.S>cap)return;let key=w.join()+':'+q,j=ids.get(key);if(j===undefined){j=list.length;ids.set(key,j);list.push({v:w,p:q});}row.push([j,amp]);}
for(let j=0;j<T;j++)if(v[j])for(let [k,site] of moves[j]){let w=v.slice();w[j]--;w[k]++;if(obs(w).S!==o.S&&site!==p)continue;add(w,p,Math.sqrt(v[j]*(v[k]+1)));}
if(mobile)for(let d of [-1,1])if(p+d>=1&&p+d<=N)add(v,p+d,1);
adj[n]=row;ob[n]=o;}
for(let i=0;i<adj.length;i++)for(let [j,w] of adj[i])if(!adj[j].some(([k,u])=>k===i&&Math.abs(u-w)<1e-12))throw Error('symmetry');
return {N,L,cap,states:list.length,anyCh:ob.some(o=>o.ch>0),anyFull:ob.some(o=>o.full>0),minChEnergy:Math.min(Infinity,...ob.filter(o=>o.ch).map(o=>o.S)),adj,ob};
}
function eig(g){let n=g.states,A=Array.from({length:n},()=>new Float64Array(n)),V=Array.from({length:n},(_,i)=>{let a=new Float64Array(n);a[i]=1;return a;});
for(let i=0;i<n;i++)for(let [j,w] of g.adj[i])A[i][j]+=w;
let scale=Math.max(...A.map(a=>a.reduce((s,x)=>s+Math.abs(x),0))),max=Infinity,sweeps=0;
for(;sweeps<60;sweeps++){max=0;for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){let apq=A[p][q];max=Math.max(max,Math.abs(apq));if(Math.abs(apq)<1e-13*Math.max(1,scale))continue;let tau=(A[q][q]-A[p][p])/(2*apq),t=(tau>=0?1:-1)/(Math.abs(tau)+Math.sqrt(1+tau*tau)),c=1/Math.sqrt(1+t*t),s=t*c,app=A[p][p],aqq=A[q][q];A[p][p]=app-t*apq;A[q][q]=aqq+t*apq;A[p][q]=A[q][p]=0;for(let k=0;k<n;k++){if(k!==p&&k!==q){let x=A[k][p],y=A[k][q];A[k][p]=A[p][k]=c*x-s*y;A[k][q]=A[q][k]=s*x+c*y;}let x=V[k][p],y=V[k][q];V[k][p]=c*x-s*y;V[k][q]=s*x+c*y;}}
if(max<1e-12*Math.max(1,scale))break;}
if(sweeps===60)throw Error('eig convergence');
let order=Array.from({length:n},(_,i)=>i).sort((a,b)=>A[a][a]-A[b][b]),ev=order.map(i=>A[i][i]);
let res=0,orth=0;for(let j=0;j<n;j++){for(let i=0;i<n;i++){let x=g.adj[i].reduce((s,[k,w])=>s+w*V[k][j],0)-A[j][j]*V[i][j];res=Math.max(res,Math.abs(x));}for(let k=0;k<n;k++){let x=0;for(let i=0;i<n;i++)x+=V[i][j]*V[i][k];orth=Math.max(orth,Math.abs(x-(j===k?1:0)));}}
if(res>1e-7||orth>1e-9)throw Error('eig residual');
return {A,V,ev,order,res,orth};}
function measure(g,e,t){let n=g.states,a=new Float64Array(n),b=new Float64Array(n);for(let j=0;j<n;j++){let x=e.V[0][j],phase=(e.A[j][j]-e.ev[0])*t,c=x*Math.cos(phase),s=-x*Math.sin(phase);for(let i=0;i<n;i++){a[i]+=e.V[i][j]*c;b[i]+=e.V[i][j]*s;}}let out={t,norm:0,full:0,ch:0,pureA:0,pureB:0};for(let i=0;i<n;i++){let p=a[i]**2+b[i]**2,o=g.ob[i];out.norm+=p;out.full+=p*o.full;out.ch+=p*o.ch;out.pureA+=p*o.pureA;out.pureB+=p*o.pureB;}return out;}
let out=[];for(let L of [3,4])for(let cap of [Math.floor(L*L/4),3*(L-1)]){let g=graph(3,L,cap),e=eig(g),rows=[];for(let k=0;k<=120;k++)rows.push(measure(g,e,.2*k));out.push({L,cap,states:g.states,res:e.res,orth:e.orth,maxCh:Math.max(...rows.map(r=>r.ch)),meanCh:rows.reduce((s,r)=>s+r.ch,0)/rows.length,maxFull:Math.max(...rows.map(r=>r.full)),meanFull:rows.reduce((s,r)=>s+r.full,0)/rows.length,rows});}
let thresholds=[];for(let L=2;L<=9;L++)for(let k=1;k<=Math.floor(L/2);k++){let B=Math.max(Math.floor(L*L/4),L-1+2*k*(L-k)),lo=graph(3,L,B-1),hi=graph(3,L,B);let test=g=>g.ob.some(o=>o.mix===k);if(test(lo)||!test(hi))throw Error('threshold');thresholds.push({L,k,B,below:false,at:true});}
return {out,thresholds};}
function finite(){
function graph(L,U,Delta,rail=false,cap=0){const p=Array.from({length:L},(_,i)=>3**i),D=3**L,C=rail?cap+1:1,N=D*C,enc=(m,r)=>m*C+r;
let order=[enc(0,cap)];for(let i=0;i<N;i++)if(i!==order[0])order.push(i);let id=new Map(order.map((x,i)=>[x,i])),adj=[],obs=[];
for(let z=0;z<N;z++){let st=order[z],m=Math.floor(st/C),r=st%C,k=0,w=0,row=[];for(let i=0;i<L;i++){let a=Math.floor(m/p[i])%3;k+=a!==0;w+=a===2;let vals=a===0?[1,2]:[0];for(let v of vals){let mm=m+(v-a)*p[i];for(let rr=0;rr<C;rr++)row.push([id.get(enc(mm,rr)),1]);}}
let E=U*(k*(L-k)+(rail?r-cap:0))+Delta*w;if(E)row.push([z,E]);adj[z]=row;obs[z]={k,w,r,correct:k===L&&w===0,wrong:k===L&&w>0,shell:(!rail||k*(L-k)+r===cap)&&w===0};}
return {L,U,Delta,rail,cap,states:N,adj,obs};}
function eig(g){let n=g.states,A=Array.from({length:n},()=>new Float64Array(n)),V=Array.from({length:n},(_,i)=>{let a=new Float64Array(n);a[i]=1;return a;});
for(let i=0;i<n;i++)for(let [j,w] of g.adj[i])A[i][j]+=w;
let scale=Math.max(...A.map(a=>a.reduce((s,x)=>s+Math.abs(x),0))),max=Infinity,sweeps=0;
for(;sweeps<60;sweeps++){max=0;for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){let apq=A[p][q];max=Math.max(max,Math.abs(apq));if(Math.abs(apq)<1e-13*Math.max(1,scale))continue;let tau=(A[q][q]-A[p][p])/(2*apq),t=(tau>=0?1:-1)/(Math.abs(tau)+Math.sqrt(1+tau*tau)),c=1/Math.sqrt(1+t*t),s=t*c,app=A[p][p],aqq=A[q][q];A[p][p]=app-t*apq;A[q][q]=aqq+t*apq;A[p][q]=A[q][p]=0;for(let k=0;k<n;k++){if(k!==p&&k!==q){let x=A[k][p],y=A[k][q];A[k][p]=A[p][k]=c*x-s*y;A[k][q]=A[q][k]=s*x+c*y;}let x=V[k][p],y=V[k][q];V[k][p]=c*x-s*y;V[k][q]=s*x+c*y;}}
if(max<1e-12*Math.max(1,scale))break;}
if(sweeps===60)throw Error('eig convergence');
let order=Array.from({length:n},(_,i)=>i).sort((a,b)=>A[a][a]-A[b][b]),ev=order.map(i=>A[i][i]);
let res=0,orth=0;for(let j=0;j<n;j++){for(let i=0;i<n;i++){let x=g.adj[i].reduce((s,[k,w])=>s+w*V[k][j],0)-A[j][j]*V[i][j];res=Math.max(res,Math.abs(x));}for(let k=0;k<n;k++){let x=0;for(let i=0;i<n;i++)x+=V[i][j]*V[i][k];orth=Math.max(orth,Math.abs(x-(j===k?1:0)));}}
if(res>1e-7||orth>1e-9)throw Error('eig residual');
return {A,V,ev,order,res,orth};}

function measure(g,e,t){let n=g.states,a=new Float64Array(n),b=new Float64Array(n);for(let j=0;j<n;j++){let x=e.V[0][j],phase=(e.A[j][j]-e.ev[0])*t,c=x*Math.cos(phase),s=-x*Math.sin(phase);for(let i=0;i<n;i++){a[i]+=e.V[i][j]*c;b[i]+=e.V[i][j]*s;}}let out={t,norm:0,correct:0,wrong:0,shell:0};for(let i=0;i<n;i++){let p=a[i]**2+b[i]**2,o=g.obs[i];out.norm+=p;out.correct+=p*o.correct;out.wrong+=p*o.wrong;out.shell+=p*o.shell;}return out;}
let out=[];for(let L of [2,3,4])for(let D of [6,36,216,1296,7776]){let U=6,g=graph(L,U,D),e=eig(g),fac=1;for(let k=1;k<L;k++)fac*=k;let J=L/(fac*U**(L-1)),rows=[];for(let k=0;k<=160;k++)rows.push(measure(g,e,k*.05/J));out.push({L,U,D,rail:false,states:g.states,maxCorrect:Math.max(...rows.map(x=>x.correct)),maxWrong:Math.max(...rows.map(x=>x.wrong)),res:e.res,orth:e.orth});}
for(let U of [3,6,12,24]){let L=3,D=20*U,g=graph(L,U,D,true,2),e=eig(g),m=measure(g,e,Math.PI/2);out.push({L,U,D,rail:true,states:g.states,m,res:e.res,orth:e.orth});}return out;}
console.log(JSON.stringify({genome:run(),recombination:recombine(),recombinationQuantum:recombQuantum(),finite:finite()},null,2));
