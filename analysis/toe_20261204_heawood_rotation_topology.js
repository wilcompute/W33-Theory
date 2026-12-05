// Node.js, exact permutation replay
function run(){
 const assert=(x,s="assertion")=>{if(!x)throw Error(s)},range=n=>Array.from({length:n},(_,i)=>i),mod=(x,n)=>((x%n)+n)%n,count=a=>{let c={};for(let x of a)c[x]=(c[x]||0)+1;return c};
 const t=[0,6,4],labels=range(21).map(i=>[Math.floor(i/3),i%3]),L=(m,d)=>mod(m+t[d],7),idx=(m,d)=>3*m+d;
 const P=range(21).map(i=>{let [m,d]=labels[i];return idx(m,mod(d+1,3))});
 const Q=range(21).map(i=>{let [m,d]=labels[i],j=mod(d+1,3);return idx(mod(L(m,d)-t[j],7),j)});
 const inv=p=>range(p.length).map(i=>p.indexOf(i)),Pm=inv(P),Qm=inv(Q),mul=(p,q)=>q.map(i=>p[i]),cycles=p=>{let s=new Set(),c=[];for(let i=0;i<p.length;i++)if(!s.has(i)){let a=[],j=i;while(!s.has(j)){s.add(j);a.push(j);j=p[j]}c.push(a)}return c};
 function group(p,q){let one=range(21),seen=new Set([one.join(",")]),todo=[one];for(let a of todo)for(let b of [p,q]){let c=mul(a,b),k=c.join(",");if(!seen.has(k)){seen.add(k);todo.push(c)}}return todo}
 let cases=[];
 for(let q of [Q,Qm]){let G=group(P,q),F=cycles(mul(P,q));assert(G.length===21);assert(G.every(g=>g.some((x,i)=>x!==i)?g.every((x,i)=>x!==i):true));cases.push({face_cycles:F,face_sizes:F.map(c=>2*c.length),group_order:G.length,genus:(9-F.length)/2})}
 assert(cases[0].genus===1&&cases[1].genus===3);
 // All oriented rotation systems: bit 0..6 reverses point, 7..13 reverses line.
 let genera=[],profiles=[],dist=range(15).map(()=>({}));
 for(let bits=0;bits<2**14;bits++){
  let a=P.map((v,i)=>(bits>>labels[i][0]&1)?Pm[i]:v),b=Q.map((v,i)=>(bits>>(7+L(...labels[i]))&1)?Qm[i]:v);
  let c=cycles(mul(a,b)),g=(9-c.length)/2;assert(Number.isInteger(g)&&g>=1&&g<=4);
  genera.push(g);profiles.push(c.map(c=>2*c.length).sort((a,b)=>a-b).join(","));let h=bits.toString(2).replaceAll("0","").length;dist[h][g]=(dist[h][g]||0)+1
 }
 let transitions={},delta={};for(let i=0;i<genera.length;i++)for(let j=0;j<14;j++){let k=i^(1<<j);if(k<i)continue;let a=genera[i],b=genera[k],x=[Math.min(a,b),Math.max(a,b)].join("->");transitions[x]=(transitions[x]||0)+1;let d=Math.abs(a-b);assert(d<=1);delta[d]=(delta[d]||0)+1}
 let code={};for(let g=1;g<=4;g++){let F=9-2*g;code[g]={vertices:14,edges:21,faces:F,logical_qutrits:2*g,ground_dimension:3**(2*g),cycle_rank:8,face_rank:F-1}}
 return {labels,point_rotation:P,line_rotation:Q,regular_cases:cases,rotation_systems:2**14,genus_counts:count(genera),face_profiles:count(profiles),hamming_distance_from_flat:dist,one_reversal_transition_counts:transitions,absolute_genus_change:delta,code,scope:"oriented cellular rotation systems on fixed graph, not a reversible physical genus-change Hamiltonian; face checks change with embedding"};
}
console.log(JSON.stringify(run(),null,2));
