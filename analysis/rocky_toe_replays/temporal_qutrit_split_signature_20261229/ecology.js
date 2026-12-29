function run(B=2,modes=['catalytic','paid','mixed','scramble','freeKey']){
const q=3,N=96,T=240,G=7;
const rng=s=>()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s/2**32};
function apply(x,k,d,e,w,op,mode,inv=false){let [kind,i,j,v]=op;if(kind===0){let g=x[i]-q;if(g<0)return;let h=(j+((j-i+N)%N===1?1:-1)+N)%N;if(g>=1&&g<=3&&!d[j])return;if(g>=4&&x[h]<q+4)return;let f=g===0?0:(k[(j+1)%N]+(g-1)%3)%q;let toll=mode==='paid'&&g>=4?1:0;if(x[j]===f&&e[i]>0&&(!toll||e[h]>0)){x[j]=q+g;e[i]--;if(toll){e[h]--;w[j]++;}}else if(x[j]===q+g&&(!toll||w[j]>0)){x[j]=f;e[i]++;if(toll){e[h]++;w[j]--;}}}
else if(kind===1){if(x[i]>=q){let g=x[i]-q,a=v%G,b=Math.floor(v/G);if(g===a)x[i]=q+b;else if(g===b)x[i]=q+a;}}
else { [x[i],x[j]]=[x[j],x[i]];[e[i],e[j]]=[e[j],e[i]];[w[i],w[j]]=[w[j],w[i]];if(kind===2){let a=(i+1)%N,b=(j+1)%N;[k[a],k[b]]=[k[b],k[a]];}}}
const out={};const raw={};for(let mode of modes){
 let data=[];
 for(let seed=1;seed<=64;seed++){
 let r=rng(seed),k=Array.from({length:N},()=>Math.floor(r()*q)),d=Array.from({length:N},()=>+(r()<.2)),noise=Array.from({length:N},()=>Math.floor(r()*q));
 if(mode==='freeKey')d.fill(1);
 let x=k.map((a,i)=>mode==='mixed'?noise[i]:(k[(i+1)%N]+(mode==='shifted'?1:0))%q);
 let order=Array.from({length:N},(_,i)=>i);for(let i=N-1;i>0;i--){let j=Math.floor(r()*(i+1));[order[i],order[j]]=[order[j],order[i]];}for(let i=0;i<18;i++)x[order[i]]=q;
 let e=Array(N).fill(B),w=Array(N).fill(0);let serialize=()=>[x,k,e,w].map(z=>z.join()).join('|');let init=serialize(),ops=[],rows=[];const energy=()=>e.reduce((a,b)=>a+b,0)+w.reduce((a,b)=>a+b,0)+x.filter(v=>v>=q).length;if(energy()!==B*N+18)throw Error('Einit');
 function summary(){let a=Array(G).fill(0);for(let v of x)if(v>=q)a[v-q]++;return [...a,e.reduce((a,b)=>a+b,0),w.reduce((a,b)=>a+b,0)];}
 for(let t=0;t<=T;t++){
 if(energy()!==B*N+18||Math.min(...e,...w)<0)throw Error('energy violation');if([0,20,60,120,240].includes(t))rows.push(summary());if(t===T)break;
 for(let ev=0;ev<N;ev++){let i=Math.floor(r()*N),j=(i+(r()<.5?1:-1)+N)%N,s=r(),v=Math.floor(r()*G*G),kind=s<.07?1:s<.18?2:0;if(kind===2&&mode==='noMove')kind=4;else if(kind===2&&mode==='scramble')kind=3;
 // noSocial substitutes a rejected mutation to social genes? cannot reject selectively; instead disable social copying while mutations unchanged.
 if(kind===0&&mode==='noSocial'&&x[i]>=q+4){} // use static mode-specific copy gate below
 let op=[kind,i,j,v];if(kind!==4){if(mode==='noSocial'&&kind===0&&x[i]>=q+4){}else apply(x,k,d,e,w,op,mode);}
 ops.push(op);
 }}
 for(let op of ops.reverse()){if(op[0]===4)continue;if(mode==='noSocial'&&op[0]===0&&x[op[1]]>=q+4)continue;apply(x,k,d,e,w,op,mode,true);}
 if(serialize()!==init)throw Error('inverse');data.push(rows);
 }
 raw[mode]=data;out[mode]=[0,20,60,120,240].map((t,i)=>({t,mean:Array.from({length:G+2},(_,g)=>data.reduce((s,r)=>s+r[i][g],0)/data.length)}));
}
return {out,raw};}
console.log(JSON.stringify({two:run(),one:run(1,['catalytic','paid','mixed'])},null,2));
