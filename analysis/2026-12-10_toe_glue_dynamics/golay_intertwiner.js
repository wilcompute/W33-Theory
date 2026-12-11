const b1=[15926288,15747712,14427648,14321696,15741024,15601792,13770890,12616037,12862616,14689413,12984372,4195755],b2=[7973,8559,117786,1884576,10748325,4653488,659438,2247874,2887037,2130549,675120,2673296],o1=[251944,272084,16253187],o2=[15946,6012944,10748325];
function match(b1,b2,oct1,oct2){
 const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},pop=x=>{let n=0;while(x){x&=x-1;n++}return n},words=B=>B.reduce((a,b)=>a.concat(a.map(x=>x^b)),[0]),C=words(b1),D=words(b2),O=C.filter(x=>pop(x)===8),P=D.filter(x=>pop(x)===8),B1=R(24).map(i=>oct1.findIndex(x=>x>>i&1)),B2=R(24).map(i=>oct2.findIndex(x=>x>>i&1)),type=(x,oct)=>oct.reduce((s,v,i)=>s+pop(x&v)*9**i,0);
 const t1=O.map(x=>type(x,oct1)),t2=P.map(x=>type(x,oct2)),inc=(O,i)=>O.map(x=>x>>i&1),I=R(24).map(i=>inc(O,i)),J=R(24).map(i=>inc(P,i)),p=Array(24).fill(-1);let nodes=0,used=0;
 function sig(T,I,i){let m=new Map();for(let k of R(T.length))if(I[i][k])m.set(T[k],(m.get(T[k])||0)+1);return [...m].sort((a,b)=>a[0]-b[0]).map(x=>x.join(":")).join(",")}
 // encode assigned bit pattern plus block type; max 24 bits*729 < 2^53
 function search(a,b,depth){nodes++;if(depth===24)return true;let sigB=R(24).map(j=>used>>j&1?null:sig(b,J,j)),best=null,i=-1;for(let k of R(24))if(p[k]<0){let v=sig(a,I,k),cand=R(24).filter(j=>B1[k]===B2[j]&&sigB[j]===v);if(!cand.length)return false;if(!best||cand.length<best.length){best=cand;i=k;if(cand.length===1)break}}for(let j of best){p[i]=j;used^=1<<j;if(search(a.map((v,k)=>2*v+I[i][k]),b.map((v,k)=>2*v+J[j][k]),depth+1))return true;used^=1<<j;p[i]=-1}return false}
 ck(search(t1,t2,0),"trio equivalence");let perm=x=>R(24).reduce((s,i)=>s|((x>>i&1)<<p[i]),0),S=new Set(D);ck(C.every(x=>S.has(perm(x))),"all codewords");ck(oct1.every((x,i)=>perm(x)===oct2[i]),"trio");return {permutation:p,nodes,codewordChecks:C.length,trioChecks:3,markedPairImage:p.slice(22),sourceTrio:oct1,targetTrio:oct2}
}
console.log(JSON.stringify(match(b1,b2,o1,o2),null,2));
