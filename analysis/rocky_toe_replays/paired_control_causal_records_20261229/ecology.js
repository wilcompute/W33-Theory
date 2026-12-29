function run(){
const beta=1,p=1/(1+Math.exp(beta)),H=a=>a.reduce((s,x)=>s+(x>0?-x*Math.log(x):0),0);
function choose(n,k){if(k<0||k>n)return 0;let z=1;for(let j=1;j<=k;j++)z*= (n-j+1)/j;return Math.round(z);}
function gate(i,L,b,R,E){
if(b===1&&L<E&&R<choose(i,L))return [L+1,0,R+choose(i,L+1)];
if(b===0&&L>0&&R>=choose(i,L)&&R<choose(i+1,L))return [L-1,1,R-choose(i,L)];
return [L,b,R];}
let census=[];for(let n=2;n<=12;n++)for(let E=1;E<=Math.min(n,3);E++){
let yMap=new Map(),jMap=new Map(),recMap=new Map(),lMap=new Map(),fullMap=new Map(),energy=0;
let D=Math.max(...Array.from({length:E+1},(_,l)=>choose(n,l)));
for(let mask=0;mask<2**n;mask++){let b=Array.from({length:n},(_,i)=>(mask>>i)&1),ini=b.join(''),m=b.reduce((a,b)=>a+b,0),L=0,R=0,w=p**m*(1-p)**(n-m);
let flags=[];for(let i=0;i<n;i++){let prev=L;[L,b[i],R]=gate(i,L,b[i],R,E);if(L>prev)flags.push(i);}
if(L!==Math.min(E,m)||L+b.reduce((a,b)=>a+b,0)!==m||R>=D||R!==flags.reduce((a,j,k)=>a+choose(j,k+1),0))throw Error('decode');
let y=b.join(''),j=y+':'+L,r=L+':'+R,f=j+':'+R;if(fullMap.has(f))throw Error('collision');fullMap.set(f,w);
for(let [map,key] of [[yMap,y],[jMap,j],[recMap,r],[lMap,L]])map.set(key,(map.get(key)||0)+w);
energy+=L*w;
for(let i=n-1;i>=0;i--)[L,b[i],R]=gate(i,L,b[i],R,E);if(L||R||b.join('')!==ini)throw Error('inverse');
}
let hy=H([...yMap.values()]),hl=H([...lMap.values()]),hjoint=H([...jMap.values()]),hfull=H([...fullMap.values()]),cond=hfull-hjoint,kl=0;for(let [y,w] of yMap){let m=y.replace(/0/g,'').length;kl+=w*(Math.log(w)-m*Math.log(p)-(n-m)*Math.log(1-p));}
let I=hy+hl-hjoint,gain=energy-hl,net=gain-cond;if(Math.abs(net+kl+I)>1e-10)throw Error('cycle');census.push({n,E,D,states:2**n,cond,kl,I,net});}
function summary(n,E){let dist=Array.from({length:n+1},(_,m)=>choose(n,m)*p**m*(1-p)**(n-m));let M=dist.reduce((a,b)=>a+b,0);dist=dist.map(x=>x/M);
let L=Array(E+1).fill(0),energy=0,optimal=0,greedy=0;
for(let m=0;m<=n;m++){let l=Math.min(E,m),A=choose(n,m),B=choose(n,m-l),a=A/B,t=Math.floor(a),f=a-t;L[l]+=dist[m];energy+=dist[m]*l;if(a>1)optimal+=dist[m]*((1-f)*t*Math.log(t)+f*(t+1)*Math.log(t+1))/a;}
for(let l=0;l<E;l++)greedy+=dist[l]*Math.log(choose(n,l));for(let k=E;k<n;k++)greedy+=choose(k,E)*p**(E+1)*(1-p)**(k-E)*Math.log(choose(k,E));greedy+=dist[E]*Math.log(choose(n,E));
let q=p-energy/n,db=(x,y)=>x*Math.log(x/y)+(1-x)*Math.log((1-x)/(1-y)),gain=energy-H(L);
return {n,E,full:L[E],D:Math.max(...Array.from({length:E+1},(_,l)=>choose(n,l))),gain,optimal,greedy,netOpt:gain-optimal,netGreedy:gain-greedy,netBound:-n*db(q,p)};}
let results=[];for(let n of [8,16,32,64,128,256])for(let E of [1,2,3])results.push(summary(n,E));return {p,census,results};}
console.log(JSON.stringify(run(),null,2));
