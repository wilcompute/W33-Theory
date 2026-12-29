function run(){
const p=1/(1+Math.exp(1)),n=4,birth=1-(1-p)**n;
function permute(s,G,ell,rev=false){
 // s: parent programs/active, child scratch, each patch key/rank/bath plus battery.
 let stages=[];for(let j=0;j<G;j++){for(let i=0;i<n;i++)stages.push([0,j,i]);for(let i=0;i<ell;i++)stages.push([1,j,i]);stages.push([2,j,0]);}
 if(rev)stages.reverse();
 for(let [kind,j,i] of stages){if(!s.active[j])continue;let a=s.patch[j],parent=s.prog[j],mode=parent[0]+2*parent[1],key=mode===0?0:a.k+mode-1;
 if(kind===0){if(s.active[j+1])continue;let r=(a.R-key+n)%n;if(a.L===0&&r===0&&a.b[i]===1){a.L=1;r=i;a.b[i]=0;}else if(a.L===1&&r===i&&a.b[i]===0){a.L=0;r=0;a.b[i]=1;}a.R=(r+key)%n;}
 else if(kind===1){if(a.L===1)s.prog[j+1][i]^=parent[i];}
 else {if(a.L===1&&s.active[j+1]===0){a.L=0;s.active[j+1]=1;}else if(a.L===0&&s.active[j+1]===1){a.L=1;s.active[j+1]=0;}}
 }}
function energy(s){return s.active.reduce((a,b)=>a+b,0)+s.patch.reduce((a,b)=>a+b.L+b.b.reduce((x,y)=>x+y,0),0);}
let census=[];
for(let ell of [2,4,8,16])for(let mode=0;mode<3;mode++)for(let shift=0;shift<2;shift++){
 let probs=0,checks=0;
 for(let k=0;k<n;k++)for(let mask=0;mask<2**n;mask++){let parent=Array.from({length:ell},(_,i)=>i<2?(mode>>i)&1:(i+k+mask)%2),b=Array.from({length:n},(_,i)=>(mask>>i)&1),s={active:[1,0],prog:[parent,Array(ell).fill(0)],patch:[{k,R:(k+shift)%n,L:0,b}]},before=JSON.stringify(s),E=energy(s),w=p**b.reduce((x,y)=>x+y,0)*(1-p)**(n-b.reduce((x,y)=>x+y,0))/n;permute(s,1,ell);if(energy(s)!==E)throw Error('energy');if(s.active[1]&&s.prog[1].join()!==parent.join())throw Error('inherit');if(!s.active[1]&&s.prog[1].some(Boolean))throw Error('scratch');probs+=s.active[1]*w;permute(s,1,ell,true);if(JSON.stringify(s)!==before)throw Error('inverse');checks++;}
 census.push({ell,mode,shift,probs,checks});
}
let deep=[];for(let ell of [4,8,16])for(let mode=0;mode<3;mode++)for(let shift=0;shift<2;shift++){
 let G=4,ok=0,means=[0,0,0,0],rng=s=>()=>{s=(1664525*s+1013904223)>>>0;return s/2**32};for(let seed=1;seed<=1024;seed++){let r=rng(seed),parent=Array.from({length:ell},(_,i)=>i<2?(mode>>i)&1:+(r()<.5)),s={active:[1,...Array(G).fill(0)],prog:[parent,...Array.from({length:G},()=>Array(ell).fill(0))],patch:Array.from({length:G},()=>{let k=Math.floor(r()*n);return {k,R:(k+shift)%n,L:0,b:Array.from({length:n},()=>+(r()<p))};})},start=JSON.stringify(s),E=energy(s);permute(s,G,ell);if(energy(s)!==E)throw Error('energy');for(let j=0;j<G;j++){if(s.active[j+1]&&s.prog[j+1].join()!==parent.join())throw Error('deep inheritance');means[j]+=s.active[j+1];}permute(s,G,ell,true);if(JSON.stringify(s)!==start)throw Error('deep rewind');ok++;}
 let q=mode===0?birth/n:mode-1===shift?birth:0;deep.push({ell,mode,shift,T:G*(n+ell+1),q,means:means.map(x=>x/ok),exact:Array.from({length:G},(_,i)=>q**(i+1)),inverse:ok});
}
let clock=[];for(let T of [9,13,21,36,52,84]){let max=Math.max(...Array.from({length:T},(_,i)=>Math.sqrt((i+1)*(T-i)))),tstar=Math.PI*max/2;let atHalf=2**(-T),at90=Math.sin(.9*Math.PI/2)**(2*T);clock.push({T,maxJ:1,tstar,completeHalf:atHalf,complete90:at90,completeStar:1,completeReturn:0});}
return {p,birth,census,deep,clock};
}
function clockCheck(){
let max=0,rows=[];for(let T of [9,13,21,36,52,84])for(let theta of [.1,.37,.9,1.4]){
let A=[1];for(let i=1;i<=T;i++)A.push(A[i-1]*(T-i+1)/i);let b=A.map((a,j)=>Math.sqrt(a)*Math.sin(theta)**j*Math.cos(theta)**(T-j)),norm=b.reduce((s,a)=>s+a*a,0),res=0;
for(let j=0;j<=T;j++){let d=b[j]*(j/Math.tan(theta)-(T-j)*Math.tan(theta)),r=(j?Math.sqrt(j*(T-j+1))*b[j-1]:0)-(j<T?Math.sqrt((j+1)*(T-j))*b[j+1]:0);res=Math.max(res,Math.abs(d-r));}
max=Math.max(max,res,Math.abs(norm-1));rows.push({T,theta,norm,res});
}if(max>1e-10)throw Error('Schrodinger');return {max,rows};}
console.log(JSON.stringify({population:run(),clockODE:clockCheck()},null,2));
