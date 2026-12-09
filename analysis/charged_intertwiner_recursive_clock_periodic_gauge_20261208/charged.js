function charged(){
const R=n=>Array.from({length:n},(_,i)=>i),ep=(a,b)=>a===b?0:a===0?1:-1, dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),assert=(x,m)=>{if(!x)throw Error(m||"assert")},S=(a,b)=>ep(a,b)/Math.sqrt(2);
let A=R(16).map(i=>S(i&1,i>>1&1)*S(i>>2&1,i>>3&1)),B=R(16).map(i=>S(i&1,i>>2&1)*S(i>>1&1,i>>3&1)),C=B.map((x,i)=>(x-A[i]/2)*2/Math.sqrt(3)),basis=[A,C];
function local(f,r,mask){let ext=3-f-r,old=R(3).filter(j=>mask>>j&1).concat(3),next=R(3).filter(j=>(mask^(1<<f)^(1<<r))>>j&1).concat(3),states=a=>a.length===2?[R(4).map(i=>S(i&1,i>>1&1))]:basis;return states(next).map(v=>states(old).map(u=>{let amp=0;for(let a of R(u.length))for(let b of R(v.length))for(let x of [0,1]){let get=(list,s,j)=>s>>list.indexOf(j)&1;if(get(old,a,3)!==get(next,b,3))continue;if(old.includes(ext)&&get(old,a,ext)!==get(next,b,ext))continue;let c=u[a]*v[b];for(let j of [f,r]){let create=!old.includes(j),z=create?get(next,b,j):get(old,a,j),delta=create===(j===f);c*=delta?+(x===z):ep(x,z)}amp+=c}return amp}))}
let vectors=[];for(let ext of R(3)){let [f,r]=R(3).filter(j=>j!==ext),v=local(f,r,1<<ext).map(x=>x[0]);vectors.push(v)}
let gram=vectors.map(v=>vectors.map(w=>dot(v,w))),det=gram[0][0]*gram[1][1]-gram[0][1]**2;assert(det>0.1);
// fixed-charge normalized neutral sign extension with phase i^n, compare both orders in local adjacent-plaquette geometry.
// labels e shared, a external to p but boundary q, b external q boundary p at endpoint, and same at other endpoint.
let checks=0,fail=0,anticommute=0;for(let m=0;m<64;m++){let x=R(6).map(i=>m>>i&1),qa=x[0]^x[1]^x[2],qb=x[3]^x[4]^x[5];if(x[0]!==x[3])continue;let dp=2-2*(x[1]+x[4]),dq=2-2*(x[2]+x[5]),ratio=((dp-dq)%4+4)%4;fail+=+(ratio!==2*(qa^qb));anticommute+=+(ratio===2);checks++}assert(fail===0);
// cocycle and projective flux representation for twisted Z2 double.
let w=(a,b,c)=>(a*b*c)%2,viol=0;for(let a of [0,1])for(let b of [0,1])for(let c of [0,1])for(let d of [0,1])viol+=+((w(b,c,d)^w(a,b^c,d)^w(a,b,c)^w(a^b,c,d)^w(a,b,c^d))!==0);assert(!viol);let anyons=[{g:0,r:0,theta:0},{g:0,r:2,theta:0},{g:1,r:1,theta:1},{g:1,r:3,theta:3}];for(let {g,r} of anyons)assert((2*r)%4===2*g);
return {chargedChannels:vectors,gram,rank:2,adjacentPhaseChecks:checks,anticommute,fail,cocycleViolations:viol,anyons}
}
console.log(JSON.stringify(charged(),null,2));
