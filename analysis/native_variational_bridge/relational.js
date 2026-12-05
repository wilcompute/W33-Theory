function relational(){
 const m=x=>(x%3+3)%3,ok=(v,s)=>{if(!v)throw Error(s)},G=Array.from({length:27},(_,i)=>[i%3,Math.floor(i/3)%3,Math.floor(i/9)]),id=([a,b,c])=>m(a)+3*m(b)+9*m(c),mul=([a,b,c],[d,e,f])=>[m(a+d),m(b+e),m(c+f+b*d)],U=([a,b,c],j)=>[m(j+a),m(c+b*j)];
 let n=0;for(let g of G)for(let h of G)for(let j=0;j<3;j++){let [k,p]=U(h,j),[l,q]=U(g,k),[r,s]=U(mul(g,h),j);ok(l===r&&m(p+q)===s,"representation");n++}
 const X=[1,0,0],Z=[0,1,0];
 // exact verification of invariant encoding basis 1/sqrt(27) sum_g |g> U_g|j>.
 let basis=Array.from({length:3},(_,j)=>new Map(G.map(g=>{let [k,p]=U(g,j);return [3*id(g)+k,p]})));
 let checks=0;for(let h of G)for(let b of basis)for(let [i,p] of b){let g=G[Math.floor(i/3)],[k,q]=U(h,i%3),v=3*id(mul(h,g))+k;ok(b.get(v)===m(p+q),"invariance");checks++}
 ok(new Set(basis.flatMap(b=>[...b.keys()])).size===81,"orthogonal supports");
 // count orbits with phases for joint fixed space of X,Z, general monomial operators.
 function fixed(N,actions){let un=new Set(Array.from({length:N},(_,i)=>i)),dim=0,orbits=[];while(un.size){let root=un.values().next().value,phase=new Map([[root,0]]),Q=[root],consistent=true;for(let i of Q){un.delete(i);for(let f of actions){let [j,p]=f(i),q=m(phase.get(i)+p);if(phase.has(j)){if(phase.get(j)!==q)consistent=false}else{phase.set(j,q);Q.push(j)}}}orbits.push({size:Q.length,consistent});dim+=+consistent}return {dim,orbits}}
 const single=fixed(3,[j=>U(X,j),j=>U(Z,j)]),dual=fixed(9,[X,Z].map(h=>i=>{let [a,p]=U(h,Math.floor(i/3)),[b,q]=U(h,i%3);return [3*a+b,m(p-q)]})),regular=fixed(81,[X,Z].map(h=>i=>{let [j,p]=U(h,i%3);return [3*id(mul(h,G[Math.floor(i/3)]))+j,p]}));
 ok(single.dim===0&&dual.dim===1&&regular.dim===3,"fixed dims");
 // conditional recovery for each basis/reference outcome, and operator commutation
 let recover=0,commute=0;for(let g of G)for(let j=0;j<3;j++){let [k,p]=U(g,j),inv=G.find(h=>id(mul(h,g))===0),[l,q]=U(inv,k);ok(l===j&&m(p+q)===0,"recovery");recover++}
 // intertwiner O_A acting blockwise U_g A U_g^dagger. Check A=X,Z on all 81 basis states and both global generators.
 function obs(a,i){let g=G[Math.floor(i/3)],inv=G.find(h=>id(mul(h,g))===0),[j,p]=U(inv,i%3),[k,q]=U(a,j),[l,r]=U(g,k);return [3*id(g)+l,m(p+q+r)]}
 function gauge(h,i){let [j,p]=U(h,i%3);return [3*id(mul(h,G[Math.floor(i/3)]))+j,p]}
 for(let h of [X,Z])for(let a of [X,Z])for(let i=0;i<81;i++){let [j,p]=gauge(h,i),[k,q]=obs(a,j),[l,r]=obs(a,i),[v,w]=gauge(h,l);ok(k===v&&m(p+q)===m(r+w),"obs gauge");commute++}
 return {groupOrder:27,representationTests:n,encodingInvarianceTests:checks,conditionalRecoveryTests:recover,relationalObservableTests:commute,single,dual,regular};
}
console.log(JSON.stringify(relational(),null,2));
