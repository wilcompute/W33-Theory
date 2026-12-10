'use strict';
const G=[[8,17,33,27,56,49],[13,23,38,33,54,51],[20,29,44,38,47,42],[24,32,39,27,52,44],[26,35,48,44,43,46],[30,11,31,33,53,48],[12,29,51,39,40,34],[17,40,52,48,25,50],[16,0,36,38,55,52],[19,35,42,31,45,39],[30,41,45,51,36,50],[26,5,21,27,55,45],[23,45,53,52,6,37],[22,1,41,44,56,53],[24,40,46,36,49,31],[16,32,49,42,41,37],[8,47,54,45,15,46],[7,0,43,39,53,54],[19,41,34,21,48,38],[29,49,55,53,9,18],[28,2,32,48,54,55],[22,11,51,46,32,18],[13,43,47,49,21,50],[12,1,25,31,55,47],[14,3,35,51,56,55],[7,23,49,34,35,28],[34,4,11,52,47,56],[28,0,42,50,11,3],[20,25,43,51,27,37],[19,2,6,36,56,43],[10,5,40,42,54,56],[14,5,44,50,23,9],[20,3,15,21,53,40],[34,1,46,37,0,5],[26,6,25,42,33,18],[24,4,9,41,54,25],[10,8,48,37,29,14],[12,15,36,44,33,28],[39,2,50,18,1,8],[17,9,6,46,38,3],[30,7,14,32,47,6],[15,13,52,18,35,10],[30,2,15,34,27,9],[4,17,45,28,29,22],[31,4,37,3,2,13],[16,12,10,11,43,9],[16,4,21,39,33,14],[26,16,22,23,40,2],[36,7,18,5,4,20],[22,19,15,0,25,14],[22,7,27,31,38,10],[21,10,28,1,6,24],[41,12,3,8,7,26],[32,19,5,13,12,17],[35,20,1,17,16,30],[11,24,8,20,19,23],[0,30,13,26,24,29]];
function control(G){
let R=n=>Array.from({length:n},(_,i)=>i),p=101,mod=x=>(x%p+p)%p,n=G.length,Q=G.map((a,i)=>R(n).map(j=>i===j?3:+a.includes(j))),B=new Map(),S=[];
function add(v,commit){v=v.map(mod);for(let [i,b] of B){let c=v[i];v=v.map((x,j)=>mod(x-c*b[j]))}let i=v.findIndex(x=>x);if(i<0)return false;if(commit){let f=R(p).find(x=>mod(x*v[i])===1);B.set(i,v.map(x=>mod(x*f)))}return true}
add(Q[0],true);S.push(0);while(true){let v=R(n).find(i=>!S.includes(i)&&S.some(j=>G[j].includes(i))&&add(Q[i],false));if(v===undefined)break;add(Q[v],true);S.push(v)}
let dist=S.map(i=>{let D=new Map([[i,0]]),A=[i];for(let j of A)for(let k of G[j])if(S.includes(k)&&!D.has(k)){D.set(k,D.get(j)+1);A.push(k)}return Math.max(...D.values())});
let omitted=R(n).filter(i=>!S.includes(i));if(omitted.some(i=>add(Q[i],false))||S.length!==37)throw Error("basis");
return {selected:S,omitted,rank:B.size,diameter:Math.max(...dist),edges:S.reduce((s,i)=>s+G[i].filter(j=>S.includes(j)).length,0)/2,LieDimension:37**2,minimumIndividualProjectorCount:37}
}
console.log(JSON.stringify(control(G),null,2));
