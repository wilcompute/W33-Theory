function gauge(){
 const ok=(x,s)=>{if(!x)throw Error(s)},rows=[];
 for(const q of [3,5,9,17]){const mod=x=>(x%q+q)%q,states=[],idx=new Map(),G=(x,e)=>e.map((v,i)=>mod(v-e[(i+3)%4]-(+(i===x)-+(i===0))));for(let x=0;x<4;x++)for(let t=0;t<q;t++){let e=Array(4).fill(t);for(let i=0;i<x;i++)e[i]=mod(t-1);ok(G(x,e).every(v=>v===0),"Gauss");idx.set(x+":"+e.join(),states.length);states.push({x,e})}
 const hop=(s,j)=>{let {x,e}=s,t=(j+1)%4;if(x!==j&&x!==t)return null;let a=e.slice();a[j]=mod(a[j]+(x===j?-1:1));return {x:x===j?t:j,e:a}},mag=s=>({x:s.x,e:s.e.map(x=>mod(x+1))}),loc=s=>idx.get(s.x+":"+s.e.join()),N=states.length,hs=Array.from({length:4},(_,j)=>states.map(s=>{let t=hop(s,j);return t===null?-1:loc(t)})),ms=states.map(s=>loc(mag(s)));ok(hs.every(h=>h.every((t,i)=>t===-1||h[t]===i))&&new Set(ms).size===N,"bijection");
 let check=0;for(let x=0;x<4;x++)for(let t=0;t<q**4;t++){let e=Array.from({length:4},(_,i)=>Math.floor(t/q**i)%q),s={x,e};for(let j=0;j<4;j++){let a=hop(s,j);if(a){ok(G(x,e).join()===G(a.x,a.e).join(),"all sectors");check++}}ok(G(x,e).join()===G(x,mag(s).e).join(),"magnetic");check++}
 // Exact finite step: disjoint link pair rotations, electric onsite phase and magnetic Fourier diagonal phase.
 let runs=[];for(let coupling of [0,.4,2]){let v=Array.from({length:N},(_,i)=>[+(i===0),0]),data=[],normErr=0;function rot(a,b,c,s){return [c*a[0]+s*b[1],c*a[1]-s*b[0]]}function phase(a,p){return [a[0]*Math.cos(p)-a[1]*Math.sin(p),a[0]*Math.sin(p)+a[1]*Math.cos(p)]}
 for(let t=1;t<=24;t++){for(let j=0;j<4;j++){let w=v.map(a=>a.slice()),c=Math.cos(.22),s=Math.sin(.22);for(let i=0;i<N;i++)if(hs[j][i]>=0)w[i]=rot(v[i],v[hs[j][i]],c,s);v=w}
 v=v.map((a,i)=>phase(a,-coupling*.1*states[i].e.reduce((s,x)=>s+Math.min(x,q-x)**2,0)));
 let w=v.map(()=>[0,0]);for(let x=0;x<4;x++)for(let k=0;k<q;k++){let a=[0,0];for(let j=0;j<q;j++){let b=phase(v[x*q+j],-2*Math.PI*j*k/q);a[0]+=b[0];a[1]+=b[1]}a=phase(a,.24*Math.cos(2*Math.PI*k/q));for(let j=0;j<q;j++){let b=phase(a,2*Math.PI*j*k/q);w[x*q+j][0]+=b[0]/q;w[x*q+j][1]+=b[1]/q}}v=w;
 let p=v.map(a=>a[0]**2+a[1]**2),sum=p.reduce((a,b)=>a+b,0);normErr=Math.max(normErr,Math.abs(sum-1));if([4,8,16,24].includes(t)){let matter=Array.from({length:4},(_,x)=>p.slice(x*q,(x+1)*q).reduce((a,b)=>a+b,0)),electric=p.reduce((s,a,i)=>s+a*states[i].e.reduce((s,x)=>s+Math.min(x,q-x)**2,0),0),rho=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>{let r=0,z=0;for(let k=0;k<q;k++){if(states[i*q+k].e.join()!==states[j*q+k].e.join())continue;let a=v[i*q+k],b=v[j*q+k];r+=a[0]*b[0]+a[1]*b[1];z+=a[1]*b[0]-a[0]*b[1]}return r*r+z*z}));data.push({t,matter,electric,physicalMatterPurity:matter.reduce((s,x)=>s+x*x,0)})}}
 ok(normErr<1e-10,"norm");runs.push({coupling,normErr,data})}
 // Pauli X error patterns: Gauss residual map on 4 matter and 4 links. Z errors invisible.
 let single=0,undetected=0,pairs=0,pairUndetected=0;const residual=(a,b)=>a.map((x,i)=>mod(b[i]-b[(i+3)%4]-x));for(let i=0;i<8;i++)for(let x=1;x<q;x++){let v=Array(8).fill(0);v[i]=x;single++;if(residual(v.slice(0,4),v.slice(4)).every(x=>x===0))undetected++ ;for(let j=i+1;j<8;j++)for(let y=1;y<q;y++){v[j]=y;pairs++;if(residual(v.slice(0,4),v.slice(4)).every(x=>x===0))pairUndetected++;v[j]=0}}
 rows.push({q,N,fullGaussTests:check,singleShiftErrors:single,undetected,pairShiftErrors:pairs,pairUndetected,runs})}
 return rows;
}
console.log(JSON.stringify(gauge(),null,2));
