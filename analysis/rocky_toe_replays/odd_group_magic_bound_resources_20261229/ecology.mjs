function run(){
function graph(N,seed,packet=false,rinit=0,resonant=true,Delta=0,move=true){
const p=Array.from({length:N},(_,i)=>3**i),D=3**N,C=packet?3*N:1,enc=(m,pos,r)=>packet?m*C+3*pos+r:m,decode=s=>packet?[Math.floor(s/C),Math.floor(s%C/3),s%3]:[s,-1,0];
let W=new Uint8Array(D),A=new Uint8Array(D),B=new Uint8Array(D);
for(let m=0;m<D;m++){let a=Math.floor(m/p[0])%3,prev=a;A[m]+=a===1;B[m]+=a===2;for(let i=1;i<N;i++){let b=Math.floor(m/p[i])%3;A[m]+=b===1;B[m]+=b===2;W[m]+=b!==prev;prev=b;}W[m]+=prev!==a;}
let init=seed==='two'?p[0]+2*p[Math.floor(N/2)]:seed==='one'?p[0]:0,K0=W[init]+rinit;
let s0=enc(init,0,rinit),list=[s0],id=new Map([[s0,0]]),adj=[],obs=[],edges=0;
for(let z=0;z<list.length;z++){
let s=list[z],[m,pos,r]=decode(s),row=[];function add(mm,pp,rr,w=1){if(resonant&&W[mm]+rr!==K0)return;let st=enc(mm,pp,rr),j=id.get(st);if(j===undefined){j=list.length;id.set(st,j);list.push(st);}row.push([j,w]);}
for(let i=0;i<N;i++){let a=Math.floor(m/p[i])%3,vals=a===0?[1,2]:[0];for(let b of vals){let mm=m+(b-a)*p[i];if(packet&&pos===i){for(let rr=0;rr<=2;rr++)add(mm,pos,rr);}else add(mm,pos,r);}}
if(packet&&move){add(m,(pos+1)%N,r);add(m,(pos+N-1)%N,r);}
if(!resonant&&Delta!==0){let v=Delta*(W[m]+r-K0);if(v!==0)row.push([z,v]);}
adj[z]=row;edges+=row.length;obs[z]=[A[m],B[m],W[m],r,+(W[m]+r!==K0),+(A[m]>0&&B[m]>0),+(A[m]+B[m]>0)];
}
for(let i=0;i<adj.length;i++)for(let [j,w] of adj[i])if(!adj[j].some(([k,v])=>k===i&&v===w))throw Error('symmetry');
let maxRow=1;for(let row of adj)maxRow=Math.max(maxRow,row.reduce((s,x)=>s+Math.abs(x[1]),0));
return {N,seed,packet,rinit,resonant,Delta,move,K0,states:list.length,edges:edges/2,maxRow,adj,obs};
}function cheb(g,tmax=20,step=1,extra=0){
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

let out=[];for(let [N,seed,pk,r,res,D,mv,t,step] of [
[6,'two',false,0,true,0,false,12,1],
[8,'two',false,0,true,0,false,12,1],
[10,'two',false,0,true,0,false,12,1],
[8,'one',false,0,true,0,false,12,1],
[8,'blank',false,0,true,0,false,12,1],
[6,'two',true,0,true,0,true,12,1],
[6,'two',true,2,true,0,true,12,1],
[6,'blank',true,0,true,0,true,12,1],
[6,'blank',true,2,true,0,true,12,1],
[6,'blank',true,2,true,0,false,12,1],
[8,'two',true,0,true,0,true,10,1],
[5,'two',false,0,false,0,false,4,.25],
[5,'two',false,0,false,2,false,4,.25],
[5,'two',false,0,false,8,false,4,.25],
[5,'two',false,0,false,32,false,4,.25],
[5,'two',false,0,true,0,false,4,.25],
[4,'blank',true,2,false,8,true,4,.25],
[4,'blank',true,2,false,32,true,4,.25],
[4,'blank',true,2,true,0,true,4,.25]
]){let g=graph(N,seed,pk,r,res,D,mv);out.push(cheb(g,t,step));}return out;}
function vacancy(){
function graph(N,M,railMove,fuelMove,rinit=2){
const p=Array.from({length:N},(_,i)=>4**i),D=4**N,C=3*N,enc=(m,pos,r)=>m*C+3*pos+r,decode=s=>[Math.floor(s/C),Math.floor(s%C/3),s%3],label=a=>a<2?0:a-1;
let W=new Uint8Array(D),A=new Uint8Array(D),B=new Uint8Array(D),Q=new Uint8Array(D);
for(let m=0;m<D;m++){let a=Math.floor(m/p[0])%4,prev=label(a),first=prev;A[m]+=a===2;B[m]+=a===3;Q[m]+=a>0;for(let i=1;i<N;i++){let b=Math.floor(m/p[i])%4;A[m]+=b===2;B[m]+=b===3;Q[m]+=b>0;W[m]+=label(b)!==prev;prev=label(b);}W[m]+=prev!==first;}
let init=0;for(let i=0;i<M;i++)init+=p[1+2*i];let K0=W[init]+rinit,s0=enc(init,0,rinit),list=[s0],id=new Map([[s0,0]]),adj=[],obs=[],edges=0;
for(let z=0;z<list.length;z++){let s=list[z],[m,pos,r]=decode(s),row=[];function add(mm,pp,rr,w=1){if(W[mm]+rr!==K0)return;if(Q[mm]!==M)throw Error('fuel');let st=enc(mm,pp,rr),j=id.get(st);if(j===undefined){j=list.length;id.set(st,j);list.push(st);}row.push([j,w]);}
for(let i=0;i<N;i++){let a=Math.floor(m/p[i])%4,vals=a===1?[2,3]:a>1?[1]:[];for(let b of vals){let mm=m+(b-a)*p[i];if(pos===i){for(let rr=0;rr<=2;rr++)add(mm,pos,rr);}else add(mm,pos,r);}
if(fuelMove){let j=(i+1)%N,b=Math.floor(m/p[j])%4;if((a===0&&b===1)||(a===1&&b===0))add(m+(b-a)*p[i]+(a-b)*p[j],pos,r);}
}
if(railMove){add(m,(pos+1)%N,r);add(m,(pos+N-1)%N,r);}
adj[z]=row;edges+=row.length;obs[z]=[A[m],B[m],W[m],r,Q[m]-A[m]-B[m],+(A[m]>0&&B[m]>0),+(A[m]+B[m]>0)];
}
for(let i=0;i<adj.length;i++)for(let [j,w] of adj[i])if(!adj[j].some(([k,v])=>k===i&&v===w))throw Error('sym');
let maxRow=1;for(let row of adj)maxRow=Math.max(maxRow,row.reduce((s,x)=>s+Math.abs(x[1]),0));return {N,fuelCount:M,railMove,fuelMove,rinit,K0,states:list.length,edges:edges/2,maxRow,adj,obs};
}function cheb(g,tmax=20,step=1,extra=0){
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

let out=[];for(let [M,rail,fuel,r] of [[2,false,false,2],[2,true,false,2],[2,false,true,2],[2,true,true,2],[2,true,true,0],[3,true,true,2]])out.push(cheb(graph(6,M,rail,fuel,r),12,1));return out;}
function clique(){
function graph(N,seed,packet=false,rinit=0,resonant=true,Delta=0,move=true,clique=false){
const p=Array.from({length:N},(_,i)=>3**i),D=3**N,C=packet?3*N:1,enc=(m,pos,r)=>packet?m*C+3*pos+r:m,decode=s=>packet?[Math.floor(s/C),Math.floor(s%C/3),s%3]:[s,-1,0];
let W=new Uint8Array(D),A=new Uint8Array(D),B=new Uint8Array(D);
for(let m=0;m<D;m++){let a=Math.floor(m/p[0])%3,prev=a;A[m]+=a===1;B[m]+=a===2;for(let i=1;i<N;i++){let b=Math.floor(m/p[i])%3;A[m]+=b===1;B[m]+=b===2;W[m]+=b!==prev;prev=b;}W[m]+=prev!==a;}
let init=seed==='two'?p[0]+2*p[Math.floor(N/2)]:seed==='one'?p[0]:0,K0=W[init]+rinit;
let s0=enc(init,0,rinit),list=[s0],id=new Map([[s0,0]]),adj=[],obs=[],edges=0;
for(let z=0;z<list.length;z++){
let s=list[z],[m,pos,r]=decode(s),row=[];function add(mm,pp,rr,w=1){if(resonant&&W[mm]+rr!==K0)return;let st=enc(mm,pp,rr),j=id.get(st);if(j===undefined){j=list.length;id.set(st,j);list.push(st);}row.push([j,w]);}
for(let i=0;i<N;i++){let a=Math.floor(m/p[i])%3,vals=clique?[0,1,2].filter(x=>x!==a):a===0?[1,2]:[0];for(let b of vals){let mm=m+(b-a)*p[i];if(packet&&pos===i){for(let rr=0;rr<=2;rr++)add(mm,pos,rr);}else add(mm,pos,r);}}
if(packet&&move){add(m,(pos+1)%N,r);add(m,(pos+N-1)%N,r);}
if(!resonant&&Delta!==0){let v=Delta*(W[m]+r-K0);if(v!==0)row.push([z,v]);}
adj[z]=row;edges+=row.length;obs[z]=[A[m],B[m],W[m],r,+(W[m]+r!==K0),+(A[m]>0&&B[m]>0),+(A[m]+B[m]>0)];
}
for(let i=0;i<adj.length;i++)for(let [j,w] of adj[i])if(!adj[j].some(([k,v])=>k===i&&v===w))throw Error('symmetry');
let maxRow=1;for(let row of adj)maxRow=Math.max(maxRow,row.reduce((s,x)=>s+Math.abs(x[1]),0));
return {N,seed,packet,rinit,resonant,Delta,move,K0,states:list.length,edges:edges/2,maxRow,adj,obs};
}function cheb(g,tmax=20,step=1,extra=0){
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

let out=[];for(let N of [6,8]){let g=graph(N,'two',false,0,true,0,false,true);out.push(cheb(g,12,1));}return out;}
function blankFinite(){
function graph(N,seed,packet=false,rinit=0,resonant=true,Delta=0,move=true){
const p=Array.from({length:N},(_,i)=>3**i),D=3**N,C=packet?3*N:1,enc=(m,pos,r)=>packet?m*C+3*pos+r:m,decode=s=>packet?[Math.floor(s/C),Math.floor(s%C/3),s%3]:[s,-1,0];
let W=new Uint8Array(D),A=new Uint8Array(D),B=new Uint8Array(D);
for(let m=0;m<D;m++){let a=Math.floor(m/p[0])%3,prev=a;A[m]+=a===1;B[m]+=a===2;for(let i=1;i<N;i++){let b=Math.floor(m/p[i])%3;A[m]+=b===1;B[m]+=b===2;W[m]+=b!==prev;prev=b;}W[m]+=prev!==a;}
let init=seed==='two'?p[0]+2*p[Math.floor(N/2)]:seed==='one'?p[0]:0,K0=W[init]+rinit;
let s0=enc(init,0,rinit),list=[s0],id=new Map([[s0,0]]),adj=[],obs=[],edges=0;
for(let z=0;z<list.length;z++){
let s=list[z],[m,pos,r]=decode(s),row=[];function add(mm,pp,rr,w=1){if(resonant&&W[mm]+rr!==K0)return;let st=enc(mm,pp,rr),j=id.get(st);if(j===undefined){j=list.length;id.set(st,j);list.push(st);}row.push([j,w]);}
for(let i=0;i<N;i++){let a=Math.floor(m/p[i])%3,vals=a===0?[1,2]:[0];for(let b of vals){let mm=m+(b-a)*p[i];if(packet&&pos===i){for(let rr=0;rr<=2;rr++)add(mm,pos,rr);}else add(mm,pos,r);}}
if(packet&&move){add(m,(pos+1)%N,r);add(m,(pos+N-1)%N,r);}
if(!resonant&&Delta!==0){let v=Delta*(W[m]+r-K0);if(v!==0)row.push([z,v]);}
adj[z]=row;edges+=row.length;obs[z]=[A[m],B[m],W[m],r,+(W[m]+r!==K0),+(A[m]>0&&B[m]>0),+(A[m]+B[m]>0)];
}
for(let i=0;i<adj.length;i++)for(let [j,w] of adj[i])if(!adj[j].some(([k,v])=>k===i&&v===w))throw Error('symmetry');
let maxRow=1;for(let row of adj)maxRow=Math.max(maxRow,row.reduce((s,x)=>s+Math.abs(x[1]),0));
return {N,seed,packet,rinit,resonant,Delta,move,K0,states:list.length,edges:edges/2,maxRow,adj,obs};
}function cheb(g,tmax=20,step=1,extra=0){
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

let out=[];for(let D of [8,32])out.push(cheb(graph(5,'blank',false,0,false,D,false),4,.25));return out;}
function localCensus(){let candidates=[];for(let x=0;x<=2;x++)for(let y=0;y<=2;y++)for(let z=0;z<=2;z++){let ok=x!==0&&y!==0&&z+y-x!==0&&z+x-y!==0&&z-x-y!==0;candidates.push({x,y,z,ok,speciesSymmetric:x===y});}
let pattern=[];for(let l=0;l<3;l++)for(let r=0;r<3;r++){let w=(a,b)=>+(a!==b),dA=w(l,1)+w(1,r)-w(l,0)-w(0,r),dB=w(l,2)+w(2,r)-w(l,0)-w(0,r);pattern.push({l,r,dA,dB});}
return {candidates,valid:candidates.filter(x=>x.ok),symmetric:candidates.filter(x=>x.ok&&x.speciesSymmetric),pattern};}
function perturb(){let rows=[];for(let N=3;N<=14;N++){let size=2**N,f=new Float64Array(size);f[0]=1;function walls(m){let w=0;for(let i=0;i<N;i++)w+=((m>>i)&1)!==((m>>((i+1)%N))&1);return w;}
for(let m=1;m<size-1;m++){let a=0;for(let i=0;i<N;i++)if((m>>i)&1)a+=f[m^(1<<i)];f[m]=a/walls(m);}
let c=0;for(let i=0;i<N;i++)c+=f[size-1-(1<<i)];let comb=1;for(let j=1;j<=N-1;j++)comb*= (N-1+j)/j;rows.push({N,c,binomialOverPower:comb/2**(N-1),diagF:-N,diagA:-N/2});}return rows;}
console.log(JSON.stringify({potts:run(),vacancy:vacancy(),clique:clique(),blank:blankFinite(),local:localCensus(),perturb:perturb()},null,2));
