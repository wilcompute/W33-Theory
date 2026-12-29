import assert from "node:assert/strict";


const N=6,M=3**N;
const pop=x=>{let s=0;while(x){s+=x&1;x>>>=1}return s};
const bits=g=>[0,...Array.from({length:5},(_,i)=>(g>>i)&1)];
const parity=g=>{let b=bits(g),r=0;for(let i=0;i<4;i++)r|=(b[i]^b[i+1])<<i;return r};
const checker=g=>g>>4&1;
const powers=Array.from({length:N},(_,i)=>3**i);
const words=Array.from({length:M},(_,j)=>powers.map(p=>Math.floor(j/p)%3));
function energy(g,w){
 let b=bits(g),s=0;
 for(let i=0;i<N;i++){let k=(i+1)%N,d=b[i]^b[k],a=w[i],c=w[k];
 if((a===0)!==(c===0)||(a&&c&&((a-1)^(c-1))!==d))s+=1+d;
 }return s;
}
const fullCode=g=>bits(g).reduce((s,b,i)=>s+(b+1)*powers[i],0);
const reach=Array.from({length:32},()=>Array(5));
let bfsChecks=0,reachableTotal=0,completed=0,maxPath=0;
for(let g=0;g<32;g++){
 const E=words.map(w=>energy(g,w));
 for(let C=0;C<=4;C++){
  let prev=new Int16Array(M).fill(-1),dist=new Uint16Array(M),q=[0];prev[0]=0;
  for(let idx=0;idx<q.length;idx++){
   let a=q[idx];
   for(let j=0;j<N;j++){
    let v=words[a][j],vs=v===0?[1,2]:[0];
    for(let x of vs){let z=a+(x-v)*powers[j];if(E[z]<=C&&prev[z]===-1){prev[z]=a;dist[z]=dist[a]+1;q.push(z)}}
   }
  }
  let row=[];
  reachableTotal+=q.length;
  for(let h=0;h<32;h++){
   let id=fullCode(h),ok=prev[id]>=0;
   if(ok){let z=id;while(z){let a=prev[z],d=words[z].reduce((s,v,j)=>s+(v!==words[a][j]),0);assert.equal(d,1);assert(E[z]<=C&&E[a]<=C);bfsChecks++;z=a}completed++;maxPath=Math.max(maxPath,dist[id])}
   row.push(ok?E[id]:-1);
  }
  reach[g][C]=row;
 }
}
function extract(mem,bath,g){
 let m=mem^parity(g),out=bath.slice(),mark=0;
 for(let i=0;i<4;i++)if(!(m>>i&1)&&out[i]!==0){
   mark|=1<<i;
   if(out[i]===2)m|=1<<i;
   out[i]=0;
 }
 return {mem:m,bath:out,mark,C:pop(mark)};
}
function unextract(mem,bath,mark,g){
 let m=mem,out=bath.slice();
 for(let i=0;i<4;i++)if(mark>>i&1){
   assert.equal(out[i],0);out[i]=(m>>i&1)?2:1;m&=~(1<<i);
 }
 return {mem:m^parity(g),bath:out};
}
let extractionChecks=0;
for(let g=0;g<32;g++)for(let m=0;m<16;m++)for(let b=0;b<81;b++){
 let bath=Array.from({length:4},(_,i)=>Math.floor(b/3**i)%3),x=extract(m,bath,g),z=unextract(x.mem,x.bath,x.mark,g);
 assert.deepEqual(z,{mem:m,bath});
 assert.equal(x.bath.filter(x=>x).length+x.C,bath.filter(x=>x).length);extractionChecks++;
}
function ready(mem,bath,mask,b){return {g:-1,parent:-1,mem,bath,mask,b,mark:0,wall:0,work:0,root:false}}
function root(g){return {...ready(0,[0,0,0,0],0,0),g,root:true}}
function strict(g,mode){return mode==="always"||(mode==="native"&&checker(g))}
function trans(site,g,mode){
 if(site.root)return site;
 let h=g^site.mask;
 if(strict(g,mode)&&h!==g)return site;
 if(site.g<0){
  let a=extract(site.mem,site.bath,g),W=reach[g][a.C][h];
  if(W<0)return site;
  return {...site,g:h,parent:g,mem:a.mem,bath:a.bath,mark:a.mark,wall:W,work:a.C-W};
 }
 if(site.parent!==g||site.g!==h)return site;
 assert.equal(site.wall+site.work,pop(site.mark));
 assert.equal(reach[g][pop(site.mark)][h],site.wall);
 let a=unextract(site.mem,site.bath,site.mark,g);
 return ready(a.mem,a.bath,site.mask,site.b);
}
const etot=s=>s.bath.filter(x=>x).length+s.wall+s.work;
let transposeChecks=0;
for(let g=0;g<32;g++)for(let m=0;m<16;m++)for(let C=0;C<=4;C++)for(let mask=0;mask<32;mask++)for(let mode of ["native","ignore","always"]){
 let s=ready(m,Array.from({length:4},(_,i)=>i<C?(i%2+1):0),mask,1),t=trans(s,g,mode);
 assert.equal(etot(t),etot(s));assert.deepEqual(trans(t,g,mode),s);
 transposeChecks++;
}
const clone=s=>JSON.parse(JSON.stringify(s));
function hsh(x){return JSON.stringify(x)}
function step(s,event,mode,mobile=true){
 let [kind,i,d]=event,j=(i+d+s.length)%s.length;
 if(kind===1){
  if(mobile&&s[i].g<0&&s[j].g<0){[s[i],s[j]]=[s[j],s[i]];return "swap"}
  return null;
 }
 if(s[j].g<0)return null;
 let old=s[i],u=trans(old,s[j].g,mode);
 if(u===old)return null;
 s[i]=u;return old.g<0?"birth":"death";
}
function u32(seed){let s=seed>>>0||1;return ()=>{s^=s<<13;s^=s>>>17;s^=s<<5;return (s>>>0)/2**32}}
const rint=(rnd,n)=>Math.floor(rnd()*n);
function initial(seed,L=48,anchors=true){
 let rnd=u32(seed),p=[];
 for(let i=0;i<L;i++){
  if(i%12===0){p.push(anchors?root(0):trans(ready(0,[1,2,1,2],0,0),0,"native"));continue}
  let env=i<L/2?0:parity(9),bath=Array.from({length:4},()=>rnd()<.86?(rnd()<.5?1:2):0),r=rnd(),mask=r<.58?0:r<.96?1<<rint(rnd,5):1+rint(rnd,31);
  p.push(ready(env,bath,mask,rint(rnd,2)));
 }return p;
}
function stats(s){
 let a=s.filter(x=>x.g>=0),non=a.filter(x=>!x.root);
 let E=s.reduce((v,x)=>v+etot(x),0),wall=s.reduce((v,x)=>v+x.wall,0),work=s.reduce((v,x)=>v+x.work,0),bath=E-wall-work;
 return {live:a.length,strict:a.filter(x=>checker(x.g)).length,matching:non.filter(x=>parity(x.g)===unextract(x.mem,x.bath,x.mark,x.parent).mem).length,
   E,wall,work,bath,ready:s.length-a.length};
}
function run(seed,mode,mobile,L=48,T=240,anchors=true){
 let init=initial(seed,L,anchors),s=clone(init),rnd=u32(seed^0x9e3779b9),events=[],counts={birth:0,death:0,swap:0,wrongBirth:0,strictBirth:0,strictDeath:0},initialEnergy=stats(s).E,maxLive=stats(s).live,snapshots=[];
 for(let t=0;t<T*L;t++){
  let event=[rnd()<.20?1:0,rint(rnd,L),rnd()<.5?1:-1],i=event[1],old=s[i],res=step(s,event,mode,mobile);events.push(event);
  if(res){counts[res]++;if(res==="birth"){counts.wrongBirth+=(s[i].g!==s[i].parent);counts.strictBirth+=checker(s[i].g)}if(res==="death")counts.strictDeath+=checker(old.g)}
  if(res==="birth"||res==="death")assert.equal(etot(s[i]),etot(old));
  if(t%L===L-1){assert(stats(s).live>=1);maxLive=Math.max(maxLive,stats(s).live);assert.equal(stats(s).E,initialEnergy);if((t+1)%(30*L)===0)snapshots.push(stats(s))}
 }
 let terminal=stats(s);assert.equal(counts.birth-counts.death,terminal.live-stats(init).live);
 for(let i=events.length-1;i>=0;i--)step(s,events[i],mode,mobile);
 assert.deepEqual(s,init);
 return {init:stats(init),terminal,...counts,maxLive,snapshots,events:events.length};
}
// Exhaustively enumerate a finite 4-site model, symmetric gate transition multiplicities.
function exactSmall(mode,mobile){
 const init=[root(0),ready(0,[1,2,1,0],0,0),ready(0,[1,2,1,1],16,1),ready(0,[2,1,1,1],0,1)],states=[init],ids=new Map([[hsh(init),0]]),moves=[];
 for(let i=0;i<init.length;i++)for(let d of [-1,1])for(let k=0;k<2;k++)moves.push([k,i,d]);
 let edges=[];
 for(let u=0;u<states.length;u++){
  let a=states[u],out=[];
  for(let e of moves){let b=clone(a);step(b,e,mode,mobile);let key=hsh(b);if(!ids.has(key)){ids.set(key,states.length);states.push(b)}let v=ids.get(key);out.push(v)}
  edges.push(out);assert(states.length<100000);
 }
 let detailed=0;for(let u=0;u<edges.length;u++)for(let k=0;k<moves.length;k++){assert.equal(edges[edges[u][k]][k],u);detailed++}
 let ss=states.map(stats),mean=k=>ss.reduce((v,s)=>v+s[k],0)/ss.length;
 return {mode,mobile,states:states.length,edges:edges.length*moves.length,detailed,uniformLive:mean("live"),uniformStrict:mean("strict"),maxLive:Math.max(...ss.map(s=>s.live)),uniformWall:mean("wall"),uniformWork:mean("work"),uniformBath:mean("bath")};
}
const summarize=rr=>{
 let get=(k,x)=>k.startsWith("terminal.")?x.terminal[k.slice(9)]:x[k];
 let out={};for(let k of ["terminal.live","terminal.strict","terminal.matching","terminal.work","terminal.wall","terminal.bath","birth","death","swap","wrongBirth","strictBirth","strictDeath","maxLive"]){
  let a=rr.map(x=>get(k,x)),m=a.reduce((s,v)=>s+v,0)/a.length,se=Math.sqrt(a.reduce((s,v)=>s+(v-m)**2,0)/(a.length-1)/a.length);out[k]=[m,se];
 }
 out.strictFraction=out["terminal.strict"][0]/out["terminal.live"][0];return out;
};
let results={};
for(let [mode,mobile,anchors] of [["native",true,true],["ignore",true,true],["always",true,true],["native",false,true],["native",true,false],["ignore",true,false]]){
 let name=mode+(mobile?"_mobile":"_fixed")+(anchors?"":"_no_anchor"),rr=Array.from({length:64},(_,i)=>run(20261229+i*101,mode,mobile,48,240,anchors));results[name]={summary:summarize(rr),seeds:rr};
}
const data={extractionChecks,transposeChecks,bfsChecks,completed,reachableTotal,maxPath,small:[exactSmall("native",true),exactSmall("ignore",true),exactSmall("always",true)],results};
console.log(JSON.stringify(data,null,2));

