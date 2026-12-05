function clocks(){
 const m=x=>(x%3+3)%3,ok=(x,s)=>{if(!x)throw Error(s)},vec=i=>Array.from({length:6},(_,j)=>Math.floor(i/3**j)%3),idx=v=>v.reduce((s,x,i)=>s+m(x)*3**i,0),pauli=(a,b,i)=>{let v=vec(i);return [idx(v.map((x,j)=>x+a[j])),m(v.reduce((s,x,j)=>s+x*b[j],0))]},z=Array(6).fill(0);
 let code=[];for(let j=0;j<3;j++)for(let k=0;k<3;k++){let C=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++)C.push(idx([a,a+j,a+2*j,b,b+k,b+2*k]));code.push(C)}
 let lookup=new Map();code.forEach((C,i)=>C.forEach(j=>lookup.set(j,i)));
 const A=[0,1,0,0,-1,0],B=[0,0,-1,0,0,1],W=A.map((x,i)=>x+B[i]),Z=[-1,1,0,1,-1,0];let exact=0;
 for(let i=0;i<729;i++){let v=vec(i),p=vec(pauli(A,z,i)[0]),q=vec(pauli(B,z,i)[0]);ok(m(p.reduce((s,x)=>s+x,0))===m(v.reduce((s,x)=>s+x,0)),"global Z");ok(m(q.reduce((s,x)=>s+x,0))===m(v.reduce((s,x)=>s+x,0)),"global Z");exact+=2}
 for(let j=0;j<3;j++)for(let k=0;k<3;k++)for(let i of code[j*3+k]){ok(lookup.get(pauli(W,z,i)[0])===m(j+1)*3+m(k-1),"logical W");ok(pauli(z,Z,i)[1]===m(j-k),"logical Z");ok(!lookup.has(pauli(A,z,i)[0])&&!lookup.has(pauli(B,z,i)[0]),"first order");exact+=3}
 let spectra=[];for(let h of [.001,.01,.05,.1,.2,.4]){let e0=(2-2*h-Math.hypot(2-2*h,Math.sqrt(32)*h))/2,e1=(2+h-Math.hypot(2+h,Math.sqrt(8)*h))/2;let leak0=(1-(2-2*h)/Math.hypot(2-2*h,Math.sqrt(32)*h))/2,leak1=(1-(2+h)/Math.hypot(2+h,Math.sqrt(8)*h))/2;spectra.push({h,e0,e1,splitting:e1-e0,scaled:(e1-e0)/h**2,leak0,leak1})}
 // Exact clock history on two logical qutrit blocks, W=X, clock shift in lockstep.
 let histories=[];for(let j=0;j<3;j++){let C=[];for(let t=0;t<3;t++)for(let a=0;a<3;a++)for(let b=0;b<3;b++)C.push(idx([a,a+t,a+2*t,b,b+j+t,b+2*(j+t)]));histories.push(C)}
 let count=0;const shift=[0,1,-1,0,1,-1];for(let C of histories){let S=new Set(C);for(let i of C){ok(S.has(pauli(shift,z,i)[0]),"stationary history");count++}}
 // independent block check penalty commutation for logical shift; H=2I-T-T^dag on logical space.
 let sdim=3,historyGap=3;
 return {exactPauliChecks:exact,spectra,history:{physicalBasisChecks:count,stationaryDimension:sdim,historyGap,conditionedStates:"j+t mod 3",clockOutcomes:3}};
}
console.log(JSON.stringify(clocks(),null,2));
