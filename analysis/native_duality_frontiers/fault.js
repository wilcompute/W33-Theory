function fault(){
 const mod=x=>(x%3+3)%3,ok=(x,s)=>{if(!x)throw Error(s)},digit=(x,i)=>Math.floor(x/3**i)%3,vec=()=>Array(9).fill(0),sx=[],sz=[],dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0));
 for(let k=0;k<3;k++){let a=vec();a.fill(1,3*k,3*k+3);sx.push(a);sz.push(a.slice())}let x=vec(),z=vec();for(let k=0;k<3;k++){x[3*k+1]=1;x[3*k+2]=2;z[3*k+1]=2;z[3*k+2]=1}sx.push(x);sz.push(z);
 let lx=vec(),lz=vec();for(let [k,s] of [[1,1],[2,2]])for(let i=0;i<3;i++){lx[3*k+i]=mod(s*x[3*k+i]);lz[3*k+i]=mod(-s*z[3*k+i])}ok(dot(lx,lz)===1&&sx.every(a=>sz.every(b=>dot(a,b)===0)&&dot(a,lz)===0)&&sz.every(a=>dot(a,lx)===0),"CSS");
 const key=(a,b)=>[...sz.map(z=>dot(z,a)),...sx.map(x=>dot(x,b)),dot(lz,a),dot(lx,b)].reduce((s,x,i)=>s+x*3**i,0),S=3**8,D=9*S,synd=new Map([[0,0]]),actions=[];
 for(let i=0;i<9;i++){let r=[];for(let u=0;u<3;u++)for(let v=0;v<3;v++){let a=vec(),b=vec();a[i]=u;b[i]=v;let k=key(a,b);r.push(k);if(u||v){ok(!synd.has(k%S),"single error collision");synd.set(k%S,Math.floor(k/S))}}actions.push(r)}
 // Verify transversal SUM and single gate fault.
 function encode(j){let out=[];for(let a=0;a<3;a++)for(let b=0;b<27;b++){let v=[];for(let i=0;i<3;i++){let q=mod(a+i*j),z=digit(b,i);v.push(z,mod(z+q),mod(z+2*q))}out.push(v)}return out}
 const E=[0,1,2].map(encode),sets=E.map(e=>new Set(e.map(v=>v.join(""))));let sumTests=0;for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(let a of E[i])for(let b of E[j]){ok(sets[mod(i+j)].has(b.map((x,k)=>mod(x+a[k])).join("")),"SUM");sumTests++}
 let gateFaults=0;for(let i=0;i<9;i++)for(let a=0;a<9;a++)for(let b=0;b<9;b++)if(a||b){for(let k of [actions[i][a],actions[i][b]])ok(synd.get(k%S)===Math.floor(k/S),"pair fault");gateFaults++}
 // Exact iid qutrit depolarizing channel distribution over syndrome and logical character.
 const digits=Array.from({length:D},(_,i)=>Array.from({length:10},(_,j)=>digit(i,j))),trans=actions.map(r=>r.slice(1).map(k=>Int32Array.from(digits,v=>v.reduce((s,x,i)=>s+mod(x+digits[k][i])*3**i,0))));
 let rates=[];for(let p of [.001,.01,.05,.1,.2,.3]){let v=new Float64Array(D);v[0]=1;for(let i=0;i<9;i++){let w=new Float64Array(D);for(let j=0;j<D;j++)if(v[j]){let x=v[j];w[j]+=(1-p)*x;for(let t of trans[i])w[t[j]]+=p*x/8}v=w}
 let success=0,weightOne=0;for(let s=0;s<S;s++){let a=0;for(let j=0;j<9;j++)a=Math.max(a,v[s+j*S]);success+=a;if(synd.has(s))weightOne+=v[s+synd.get(s)*S]}
 let noisy=[];for(let q of [.001,.01,.05]){let q3=1-((1-q)**3+3*(1-q)**2*q+(1-q)*q*q/2);noisy.push({q,q3,singleRoundFailure:1-success*(1-q)**8,threeRoundFailure:1-success*(1-q3)**8})}
 ok(Math.abs(v.reduce((a,b)=>a+b,0)-1)<1e-10,"probability");rates.push({p,MLfailure:1-success,weightOneDecoderFailure:1-weightOne,noisy})}
 return {sumTests,gateFaults,uniqueSingleErrorSyndromes:synd.size,logicalX:lx,logicalZ:lz,rates};
}
console.log(JSON.stringify(fault(),null,2));
