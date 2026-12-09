function dualWilson(){
const R=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),assert=(x,m)=>{if(!x)throw Error(m||"assert")},pc=x=>{let k=0;while(x){x&=x-1;k++}return k},dot=(a,b)=>{let s=0;for(let i=0;i<a.length;i++)s+=a[i]*b[i];return s};
function tridiag(a,b){let n=a.length,lo=Math.min(...a.map((v,i)=>v-(b[i-1]||0)-(b[i]||0)))-1,hi=Math.max(...a.map((v,i)=>v+(b[i-1]||0)+(b[i]||0)))+1;for(let it=0;it<70;it++){let x=(lo+hi)/2,p=a[0]-x,k=+(p<0);for(let i=1;i<n;i++){if(Math.abs(p)<1e-15)p=-1e-15;p=a[i]-x-b[i-1]**2/p;k+=+(p<0)}if(k)hi=x;else lo=x}return (lo+hi)/2}
let out=[];for(let L of [3,4]){let F=L*L,V=2*F,vid=(x,y,s)=>2*((x+L)%L+L*((y+L)%L))+s,edges=[],em=new Map(),edge=(a,b)=>em.get(Math.min(a,b)+","+Math.max(a,b));for(let y=0;y<L;y++)for(let x=0;x<L;x++){let a=vid(x,y,0);for(let b of [vid(x,y,1),vid(x-1,y,1),vid(x,y-1,1)]){em.set(Math.min(a,b)+","+Math.max(a,b),edges.length);edges.push([a,b])}}
let faces=[],ext=[],inc=R(V).map(v=>edges.map((a,i)=>a.includes(v)?i:-1).filter(i=>i>=0));for(let y=0;y<L;y++)for(let x=0;x<L;x++){let v=[vid(x,y,0),vid(x,y,1),vid(x+1,y,0),vid(x+1,y-1,1),vid(x+1,y-1,0),vid(x,y-1,1)],es=v.map((a,i)=>edge(a,v[(i+1)%6]));faces.push(es);ext.push(v.map((a,i)=>inc[a].find(e=>e!==es[i]&&e!==es[(i+5)%6])))}
let hx=new Set(),hy=new Set();for(let i=0;i<L;i++){hx.add(edge(vid(i,0,0),vid(i,0,1)));hx.add(edge(vid(i,0,1),vid(i+1,0,0)));hy.add(edge(vid(0,i,0),vid(0,i,1)));hy.add(edge(vid(0,i,1),vid(0,i+1,0)))}
let emask=edges.map((_,j)=>faces.reduce((s,f,i)=>f.includes(j)?s^(i===F-1?0:1<<i):s,0)),D=1<<(F-1),flip=R(F).map(p=>p===F-1?D-1:1<<p),results=[];
for(let sec=0;sec<4;sec++){let offset=edges.map((_,j)=>((sec&1)?+hx.has(j):0)^((sec&2)?+hy.has(j):0)),occ=(c,j)=>(pc(c&emask[j])&1)^offset[j],num=new Uint8Array(D),amp=new Float64Array(D*F);
for(let c=0;c<D;c++){num[c]=sum(edges.map((_,j)=>occ(c,j)));for(let p=0;p<F;p++){let n=sum(ext[p].map(j=>occ(c,j)));assert(n%2===0);amp[c*F+p]=2**(-n/2)}}
for(let c=0;c<D;c++)for(let p=0;p<F;p++)assert(amp[c*F+p]===amp[(c^flip[p])*F+p]);
let sign=new Int8Array(D),q=[0],conflicts=0;sign[0]=1;for(let c of q)for(let p=0;p<F;p++){let n=sum(ext[p].map(j=>occ(c,j))),sg=-((-1)**(n/2)),next=c^flip[p],s=sg*sign[c];if(sign[next]===0){sign[next]=s;q.push(next)}else conflicts+=+(sign[next]!==s)}assert(q.length===D);results.push({sec,conflicts,states:q.length,negativeSigns:sign.reduce((s,x)=>s+(x<0),0)})
}out.push({L,dimensionPerSector:D,results})}
return out
}


console.log(JSON.stringify(dualWilson(),null,2));
