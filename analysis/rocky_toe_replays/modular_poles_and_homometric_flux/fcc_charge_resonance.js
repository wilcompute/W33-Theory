// node fcc_charge_resonance.js
const kap=1/4, m2=1;
const bonds=[[1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1]];
const fixed = [[1,0,1],[0,1,0],[0,1,1],[1,0,0]];
const dot=(p,q)=>p.reduce((s,x,i)=>s+x*q[i],0);
const sum=a=>a.reduce((s,x)=>s+x,0);
const mod=(x,n)=>((x%n)+n)%n;
const check=(x,m)=>{if(!x) throw Error(m);};
function replay(L){
 check(L%4===0,"fit exact p=pi/2");
 const sites=[];for(let x=0;x<L;x++)for(let y=0;y<L;y++)for(let z=0;z<L;z++)if((x+y+z)%2===0)sites.push([x,y,z]);
 const N=sites.length,a=L/4,modes=fixed.map(v=>v.map(x=>a*x));
 const canon=p=>{const r=p.map(x=>mod(x,L)).join(),s=p.map(x=>mod(x+L/2,L)).join();return r<s?r:s;};
 check(new Set(modes.map(canon)).size===4,"mode alias");
 const r=[0,1,2].map(i=>modes[0][i]+modes[1][i]-modes[2][i]-modes[3][i]);
 check(r.every(x=>x===0),"normal (non-Umklapp) momenta");
 const cos4=[1,0,-1,0],sin4=[0,1,0,-1];
 const D=modes.map(p=>m2+2*kap*sum(bonds.map(b=>1-cos4[mod(dot(p,b)/a,4)])));
 const Qx=modes.map(p=>kap*sum(bonds.map(b=>b[0]*sin4[mod(dot(p,b)/a,4)])));
 const q=Qx[2]+Qx[3]-Qx[0]-Qx[1];
 check(JSON.stringify(D)==="[4,3,4,3]"&&q===1/2,"dispersion/current certificate");
 let nr=[0,0]; for(const x of sites){const h=2*Math.PI*dot(r,x)/L;nr=[nr[0]+Math.cos(h),nr[1]+Math.sin(h)];}
 const op=[{id:0,add:-1},{id:1,add:-1},{id:2,add:1},{id:3,add:1}];
 function count(a,occupied){
  if(!a.length) return occupied.join()==="0,0,1,1"?1:0;
  let answer=0; for(let i=0;i<a.length;i++){const t=a[i];if(t.add<0&&!occupied[t.id])continue;const x=occupied.slice();x[t.id]+=t.add;answer+=count(a.filter((_,j)=>i!==j),x);}
  return answer;
 }
 const contractions=count(op,[1,1,0,0]); // all 4! orders, unit bosonic factors for distinct modes
 check(contractions===24&&nr[0]===N&&nr[1]===0,"quartic combinatorics");
 const V=contractions/24*nr[0]/(4*N*N*Math.sqrt(Math.sqrt(D.reduce((a,b)=>a*b,1))));
 const defect=-q*V;
 check(Math.abs(V-1/(8*N*Math.sqrt(3)))<1e-16&&Math.abs(defect+1/(16*N*Math.sqrt(3)))<1e-16,"commutator certificate");
 return {L,N,modes,D,freeEnergy:"2+sqrt(3)",Qx,q,sitePhase:nr,contractions,V,defect,volumeNormalizedDefect:N*defect};
}
console.log(JSON.stringify([4,8,12].map(replay),null,2));

