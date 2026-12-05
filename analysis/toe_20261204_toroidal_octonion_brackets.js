// Standalone Node.js replay
function test(){
 const R=n=>Array.from({length:n},(_,i)=>i),comb=(a,k)=>k===0?[[]]:a.flatMap((x,i)=>comb(a.slice(i+1),k-1).map(y=>[x,...y])),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),tr=A=>A[0].map((_,i)=>A.map(r=>r[i])),mm=(A,B)=>A.map(a=>tr(B).map(b=>dot(a,b))),sub=(A,B)=>A.map((a,i)=>a.map((x,j)=>x-B[i][j])),assert=(x,s)=>{if(!x)throw Error(s||"assertion")},count=a=>a.reduce((o,x)=>(o[x]=(o[x]||0)+1,o),{});
 const E=comb(R(7),2),bits=[1,2,4,3,6,7,5];
 function cd(a,b,n){
  if(!n)return [0,1];
  let h=1<<(n-1),u=a>=h,v=b>=h,aa=a%h,bb=b%h;
  if(!u&&!v)return cd(aa,bb,n-1);
  if(!u&&v){let [c,s]=cd(bb,aa,n-1);return [c+h,s]}
  if(u&&!v){let [c,s]=cd(aa,bb,n-1);return [c+h,s*(bb?-1:1)]}
  let [c,s]=cd(bb,aa,n-1);return [c,-s*(bb?-1:1)];
 }
 const J=R(7).map(i=>R(7).map(k=>R(7).map(j=>{if(i===j)return 0;let [c,s]=cd(bits[i],bits[j],3);return c===bits[k]?s:0})));
 assert(J.every(A=>A.every((a,i)=>a.every((x,j)=>x===-A[j][i]))),"skew");
 const bracket=(A,B)=>sub(mm(A,B),mm(B,A)),inner=(A,B)=>A.reduce((s,a,i)=>s+dot(a,B[i]),0)/2;
 assert(J.every((a,i)=>J.every((b,j)=>inner(a,b)===(i===j?3:0))));
 const rows=[],coeff=[];
 for(let [a,b] of E){let K=bracket(J[a],J[b]),c=J.map(x=>inner(K,x)/3),norm=inner(K,K),res=norm-3*dot(c,c);rows.push(E.map(([i,j])=>K[i][j]));coeff.push({a,b,c,norm,res})}
 assert(coeff.every(x=>x.c.filter(v=>v!==0).length===1&&x.res>0),"commutator");
 function rank(A){A=A.map(a=>[...a]);let k=0;for(let j=0;j<A[0].length&&k<A.length;j++){let i=A.findIndex((r,i)=>i>=k&&Math.abs(r[j])>1e-9);if(i<0)continue;[A[i],A[k]]=[A[k],A[i]];let c=A[k][j];A[k]=A[k].map(x=>x/c);for(let i=k+1;i<A.length;i++){c=A[i][j];A[i]=A[i].map((x,l)=>x-c*A[k][l])}k++}return k}
 const gens=E.map(([a,b])=>R(7).map(i=>R(7).map(j=>i===a&&j===b?1:i===b&&j===a?-1:0))),phi=(i,j,k)=>J[i][k][j];
 const action=comb(R(7),3).map(([i,j,k])=>gens.map(A=>R(7).reduce((s,l)=>s+A[l][i]*phi(l,j,k)+A[l][j]*phi(i,l,k)+A[l][k]*phi(i,j,l),0)));
 assert(rank(action)===7,"phi rank");
 const residual=[];
 for(let i=0;i<rows.length;i++){let r=rows[i].map((x,j)=>x-coeff[i].c.reduce((s,v,a)=>s+v*J[a][E[j][0]][E[j][1]],0));assert(action.every(a=>Math.abs(dot(a,r))<1e-9),"residual");residual.push(r)}
 assert(rank(residual)===14&&rank(rows)===21);
 const mod=x=>(x%7+7)%7;
 const opp=E.map(([a,b])=>{let m=mod(4*(a+b)),d=mod(a-m);d=Math.min(d,7-d);let u=[0,2,3,1][d];return E.findIndex(([x,y])=>mod(x+y-2*m)===0&&Math.min(mod(x-m),mod(m-x))===u)});
 assert(new Set(opp).size===21);
 let fail=[];for(let [i,j] of comb(R(21),2)){let a=bracket(gens[i],gens[j]),b=bracket(gens[opp[i]],gens[opp[j]]);if(inner(a,a)!==inner(b,b))fail.push({edges:[E[i],E[j]],opposite_edges:[E[opp[i]],E[opp[j]]],norms:[inner(a,a),inner(b,b)]})}
 assert(fail.length>0);
 return {cross_product_matrices:J,commutator_coefficients:coeff,commutator_norms:count(coeff.map(x=>x.norm)),G2_residual_norms:count(coeff.map(x=>x.res)),coefficient_magnitudes:count(coeff.map(x=>Math.abs(x.c.find(v=>v)))),commutator_span_rank:rank(rows),residual_rank:rank(residual),three_form_action_rank:rank(action),opposition_bracket_failures:fail.length,example:fail[0],scope:"Natural so7 edge brackets and chosen octonion orientation. No native E8/Hamiltonian identification."};
}
console.log(JSON.stringify(test(),null,2));
