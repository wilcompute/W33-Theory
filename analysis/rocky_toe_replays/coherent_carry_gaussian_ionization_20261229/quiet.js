// Shared rail local transition census and finite capture simulation (Node).
function check(L,R) {
 const T=L+R+1, initial={v:[1,...Array(L).fill(0),2],q:Array(T).fill(0),k:Array(T).fill(0)};
 function key(s){return s.v.join('')+'|'+s.q.join('')+'|'+s.k.join('')}
 function clone(s){return {v:s.v.slice(),q:s.q.slice(),k:s.k.slice()}}
 let queue=[initial],seen=new Set([key(initial)]),count=0;
 while(queue.length){let s=queue.shift(),next=[];
  const {v,q,k}=s;let a=0,b=0;while(v[a+1]===1)a++;while(v[L-b]===2)b++;
  if(a+b>L||v.slice(a+1,L+1-b).some(x=>x!==0))throw Error('core prefix');
  let p=k.indexOf(1),h=q.indexOf(1);
  if(p<0){if(q.some(x=>x)||k.some(x=>x))throw Error('inactive rail')}
  else{if(a+b!==L||p!==a||k.reduce((z,x)=>z+x,0)!==1||h<p||q.some((x,j)=>x!==(j===h?1:j>=p&&j<h?2:0)))throw Error('active invariant')}
  for(let j=1;j<=L;j++)for(let d of [1,-1]){
   let c=d===1?1:2;if(!k[j-1]&&!k[j]&&v[j-d]===c&&v[j+d]!==c&&(v[j]===0||v[j]===c)){
    let w=clone(s);w.v[j]=v[j]===0?c:0;next.push(w)
   }
  }
  for(let j=0;j<=L;j++)if(v[j]===1&&v[j+1]===2){
    if(k[j]===0&&q[j]===0){let w=clone(s);w.k[j]=1;w.q[j]=1;next.push(w)}
    else if(k[j]===1&&q[j]===1){let w=clone(s);w.k[j]=0;w.q[j]=0;next.push(w)}
  }
  for(let j=0;j<T-1;j++){
    if(q[j]===1&&q[j+1]===0){let w=clone(s);w.q[j]=2;w.q[j+1]=1;next.push(w)}
    else if(q[j]===2&&q[j+1]===1){let w=clone(s);w.q[j]=1;w.q[j+1]=0;next.push(w)}
  }
  let expected=p<0?+(a>0)+ +(b>0)+2*+(a+b<L)+ +(a+b===L):1+ +(h<T-1);
  if(next.length!==expected)throw Error('adjacency mismatch');count++;
  for(let w of next){let z=key(w);if(!seen.has(z)){seen.add(z);queue.push(w)}}
 }
 let expected=(L+1)*(L+2)/2+(L+1)*T-L*(L+1)/2;
 if(count!==expected)throw Error('count mismatch');
 return count
}
for(let L=1;L<=7;L++)for(let R=1;R<=5;R++)check(L,R);
console.log('exact local graph checks 35 layouts');
function graph(L,R,J=1,K=2){
 const core=(L+1)*(L+2)/2,base=(n,k)=>n*(n+1)/2+k, rows=Array.from({length:core},()=>[]);
 function edge(i,j,w){rows[i].push([j,w]);rows[j].push([i,w])}
 for(let n=0;n<L;n++)for(let a=0;a<=n;a++){edge(base(n,a),base(n+1,a),J);edge(base(n,a),base(n+1,a+1),J)}
 for(let s=0;s<=L;s++){let z=rows.length,T=L+R+1-s;for(let j=0;j<T;j++)rows.push([]);edge(base(L,s),z,J);for(let j=1;j<T;j++)edge(z+j-1,z+j,K)}
 const N=rows.length, deg=4, idx=new Int32Array(N*deg),val=new Float64Array(N*deg);
 for(let x=0;x<N;x++){if(rows[x].length>deg)throw Error('degree');for(let j=0;j<rows[x].length;j++)[idx[x*deg+j],val[x*deg+j]]=rows[x][j]}
 return {core,N,idx,val,deg}
}
function evolve(L,R,T=50,dt=.1){
 const {core,N,idx,val,deg}=graph(L,R);let r=new Float64Array(N),i=new Float64Array(N),rr=new Float64Array(N),ii=new Float64Array(N),ar=new Float64Array(N),ai=new Float64Array(N);r[0]=1;
 let stats=[];
 for(let t=1;t<=Math.round(T/dt);t++){
  rr.set(r);ii.set(i);
  for(let k=1;k<=13;k++){let d=dt/k;
   for(let x=0;x<N;x++){
    let a=0,b=0;for(let j=x*deg;j<(x+1)*deg;j++){let y=idx[j],w=val[j];a+=w*ii[y];b-=w*rr[y]}
    ar[x]=d*a;ai[x]=d*b;r[x]+=ar[x];i[x]+=ai[x];
   }
   [rr,ar]=[ar,rr];[ii,ai]=[ai,ii];
  }
  if(t%100===0){let n=0,c=0;for(let x=0;x<N;x++){let p=r[x]**2+i[x]**2;n+=p;if(x<core)c+=p}
   if(Math.abs(n-1)>1e-9)throw Error('norm');stats.push(c)}
 }return stats
}
for(let L of [4,8,16,32])console.log('L',L,'shared rail',L+361,'core probability t10..50',evolve(L,360));

