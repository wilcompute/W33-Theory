function run(){
const n=2,ell=2,T=n+ell+1,end=T+2;
function clone(s){return JSON.parse(JSON.stringify(s));}
function graph(N,Rmax,mode,bathMode){
function idx(j){return (j+N)%N;}
let seeds=[0,2],s={k:Array(N).fill(1),R:Array(N).fill(mode==='shifted'?0:1),b:Array.from({length:N},(_,i)=>[+(bathMode!=='empty'&&!seeds.includes(i)),0]),x:Array(N).fill(-1),g:Array(N).fill(0),L:Array(N).fill(0),c:Array(N).fill(0),d:Array(N).fill(0),h:Array(N).fill(0)};s.x[0]=0;s.x[2]=1;s.g[0]=2;s.g[2]=3;
function energy(s){return s.x.filter(v=>v>=0).length+s.L.reduce((x,y)=>x+y,0)+s.b.flat().reduce((x,y)=>x+y,0)+s.h.reduce((x,y)=>x+y,0)+s.h.reduce((x,y)=>x+Rmax-y,0);}
function update(s,i,a){let active=j=>s.x[j]>=0,busy=j=>{if(s.c[j]>0&&s.c[j]<end)return true;for(let h of [idx(j-1),idx(j+1)])if(s.c[h]>0&&s.c[h]<end&&idx(h+s.d[h])===j)return true;return false;},c=s.c[i],d=s.d[i],j=idx(i+d);
 if(a<2){let dir=a===0?-1:1,h=idx(i+dir);if(c===0&&!active(i)&&active(h)&&!busy(i)&&!busy(h)){s.c[i]=1;s.d[i]=dir;return true;}if(c===1&&d===dir){s.c[i]=0;s.d[i]=0;return true;}return false;}
 if(a>=4){if(c!==end||!active(i))return false;if(a===4&&s.h[i]<Rmax){s.h[i]++;return true;}if(a===5&&s.h[i]>0){s.h[i]--;return true;}return false;}
 function gate(t){let gene=s.x[j],key=gene===0||mode==='same'?0:s.k[i],r=(s.R[i]-key+n)%n;
 if(t<n){if(s.L[i]===0&&r===0&&s.b[i][t]){s.L[i]=1;r=t;s.b[i][t]=0;}else if(s.L[i]===1&&r===t&&!s.b[i][t]){s.L[i]=0;r=0;s.b[i][t]=1;}s.R[i]=(r+key)%n;}
 else if(t<n+ell){if(s.L[i])s.g[i]^=s.g[j]&(1<<(t-n));}
 else {if(s.x[i]<0&&s.L[i]){s.x[i]=gene;s.L[i]=0;}else if(s.x[i]===gene&&!s.L[i]){s.x[i]=-1;s.L[i]=1;}}}
 if(a===2&&c>=1&&c<end){if(c<=T)gate(c-1);s.c[i]++;return true;}
 if(a===3&&c>=2){if(c===end&&(s.h[i]||!active(j)||busy(i)||busy(j)))return false;if(c<=T+1)gate(c-2);s.c[i]--;return true;}return false;
}
let list=[s],id=new Map([[JSON.stringify(s),0]]),adj=[],E=energy(s),edges=0;
for(let z=0;z<list.length;z++){let x=list[z],row=[];for(let i=0;i<N;i++)for(let a=0;a<6;a++){let y=clone(x);if(!update(y,i,a))continue;if(energy(y)!==E)throw Error('energy');let back=clone(y),ia=a<2?a:a<4?5-a:9-a;if(!update(back,i,ia)||JSON.stringify(back)!==JSON.stringify(x))throw Error('inverse');let key=JSON.stringify(y),j=id.get(key);if(j===undefined){j=list.length;id.set(key,j);list.push(y);}row.push([j,a>=4?2:1]);}adj[z]=row;edges+=row.length;if(list.length>150000)throw Error('large graph');}
for(let i=0;i<adj.length;i++)for(let [j,w] of adj[i])if(!adj[j].some(([k,v])=>k===i&&w===v))throw Error('symmetry');
let obs=list.map(s=>{let A=s.x.filter(x=>x===0).length,B=s.x.filter(x=>x===1).length,h=s.h.reduce((x,y)=>x+y,0),complete=s.c.filter(x=>x===end).length,t=s.b.flat().reduce((x,y)=>x+y,0),L=s.L.reduce((x,y)=>x+y,0);return [A,B,h,complete,t,L]});
return {adj,obs,N,Rmax,mode,bathMode,states:list.length,edges:edges/2,E,maxRow:Math.max(...adj.map(a=>a.reduce((s,x)=>s+x[1],0)))};
}
function evolve(g,tmax=50,dt=.1){let d=g.states,re=new Float64Array(d),im=new Float64Array(d);re[0]=1;let rows=[],maxErr=0;function action(a){let b=new Float64Array(d);for(let i=0;i<d;i++)for(let [j,w] of g.adj[i])b[i]+=w*a[j];return b;}
function step(sign){let a=re.slice(),b=im.slice();for(let k=1;k<=16;k++){let x=action(b),y=action(a);for(let i=0;i<d;i++){x[i]*=sign*dt/k;y[i]*=-sign*dt/k;re[i]+=x[i];im[i]+=y[i];}a=x;b=y;}}
function measure(t){let v=Array(6).fill(0),norm=0,multi=0;for(let i=0;i<d;i++){let p=re[i]**2+im[i]**2;norm+=p;for(let k=0;k<6;k++)v[k]+=p*g.obs[i][k];if(g.obs[i][0]+g.obs[i][1]>=4)multi+=p;}maxErr=Math.max(maxErr,Math.abs(norm-1));return {t,v,norm,multi};}
for(let k=0;k<=Math.round(tmax/dt);k++){if(k%10===0)rows.push(measure(k*dt));if(k<Math.round(tmax/dt))step(1);}
for(let k=0;k<Math.round(tmax/dt);k++)step(-1);let inverse=1-re[0]**2-im[0]**2;
if(Math.abs(inverse)>1e-7||maxErr>1e-7)throw Error('unitarity');let mean=Array.from({length:6},(_,i)=>rows.filter(r=>r.t>=10).reduce((s,r)=>s+r.v[i],0)/rows.filter(r=>r.t>=10).length);
return {...g,adj:undefined,obs:undefined,rows,mean,maxErr,inverse};}
let out=[];for(let mode of ['aligned','shifted','same'])for(let R of [0,2,4])out.push(evolve(graph(4,R,mode,'hot')));
out.push(evolve(graph(4,4,'aligned','empty')));
for(let mode of ['aligned','shifted'])for(let R of [0,2])out.push(evolve(graph(5,R,mode,'hot'),30));
return out;}
console.log(JSON.stringify(run(),null,2));
