const fs=require('fs');
function certify(d){
 const R=n=>Array.from({length:n},(_,i)=>i),m=x=>(x%3+3)%3,unit=i=>R(8).map(j=>+(i===j)),I=R(8).map(unit),dot=(a,b)=>m(a.reduce((s,x,i)=>s+x*b[i],0)),key=a=>a.join(""),assert=(x,s)=>{if(!x)throw Error(s)},matkey=A=>A.flat().join(""),lin=(A,v)=>R(8).map(i=>m(A.reduce((s,a,j)=>s+a[i]*v[j],0))),mul=(A,B)=>B.map(v=>lin(A,v));
 let rank1=[];for(let [id,g] of d.rank1_generators.entries()){
 let B=g.M.map((v,j)=>v.map((x,i)=>m(x-I[j][i]))),u=B.find(v=>v.some(x=>x));let i=u.findIndex(x=>x);u=u.map(x=>m(x*u[i]));let v=B.map(x=>x[i]);assert(B.every((a,j)=>a.every((x,i)=>x===m(u[i]*v[j]))),"factor");if(dot(u,v)===0)rank1.push({u,v,word:[[id,1]]})}
 const elems=new Map(d.elementary_direct.map(e=>[`${e.i},${e.j},${e.c}`,{...e,proof:{direct:e.path}}]));
 function linearSpan(list,which){
 let groups=new Map();for(let g of list){let a=g[which],b=g[which==="u"?"v":"u"],i=a.findIndex(x=>x),s=a[i];a=a.map(x=>m(x*s));b=b.map(x=>m(x*s));let k=key(a);if(!groups.has(k))groups.set(k,{a,basis:[]});groups.get(k).basis.push({b,word:g.word})}
 for(let {a,basis} of groups.values()){let i=a.findIndex(x=>x);if(a.some((x,j)=>x&&j!==i))continue;let q=[{b:R(8).map(()=>0),word:[]}],seen=new Map([[key(q[0].b),q[0].word]]);
 for(let g of basis){let len=q.length;for(let j=0;j<len;j++)for(let c of [1,2]){let b=q[j].b.map((x,i)=>m(x+c*g.b[i])),k=key(b);if(!seen.has(k)){let w=q[j].word.concat(g.word.map(([id,s])=>[id,m(s*c)]));seen.set(k,w);q.push({b,word:w})}}if(q.length===3**7)break}
 for(let j=0;j<8;j++)if(j!==i)for(let c of [1,2]){let b=unit(j).map(x=>x*c),w=seen.get(key(b));if(!w)continue;let ij=which==="u"?[i,j]:[j,i],k=`${ij[0]},${ij[1]},${c}`;if(!elems.has(k)){let A=I;for(let [id,p] of w)for(let t=0;t<p;t++)A=mul(A,d.rank1_generators[id].M);let T=I.map(v=>v.slice());T[ij[1]][ij[0]]=c;assert(matkey(A)===matkey(T),"product witness");elems.set(k,{i:ij[0],j:ij[1],c,proof:{rank1_sum:w}})}}
 }}
 linearSpan(rank1,"u");linearSpan(rank1,"v");
 let before=elems.size,changed=true;while(changed){changed=false;let es=[...elems.values()];for(let a of es)for(let b of es){if(a.j!==b.i||a.i===b.j)continue;let c=m(a.c*b.c),k=`${a.i},${b.j},${c}`;if(!elems.has(k)){elems.set(k,{i:a.i,j:b.j,c,proof:{commutator:[`${a.i},${a.j},${a.c}`,`${b.i},${b.j},${b.c}`]}});changed=true}}}
 function det(A){A=R(8).map(i=>R(8).map(j=>A[j][i]));let p=1;for(let j=0;j<8;j++){let i=A.findIndex((r,i)=>i>=j&&r[j]);if(i<0)return 0;if(i!==j){[A[i],A[j]]=[A[j],A[i]];p=m(-p)}p=m(p*A[j][j]);A[j]=A[j].map(x=>m(x*A[j][j]));for(let i=j+1;i<8;i++){let c=A[i][j];A[i]=A[i].map((x,k)=>m(x-c*A[j][k]))}}return p}
 let det2=d.selected_generators.findIndex(g=>det(g.M)===2);assert(det2>=0&&elems.size===112,"full group");
 let order=1n;for(let i=0;i<8;i++)order*=3n**8n-3n**BigInt(i);
 return {direct:d.elementary_direct.length,from_rank1_span:before,after_commutator:elems.size,elementary:[...elems.values()],determinant2_witness:d.selected_generators[det2],group_order:String(order),scope:"Exact GL8 group generation from direct elementary matrices, commuting rank-one products and commutators; geometry+reservoir fiber, not protected logical gates."};
}
console.log(JSON.stringify(certify(JSON.parse(fs.readFileSync(0,'utf8'))),null,2));
