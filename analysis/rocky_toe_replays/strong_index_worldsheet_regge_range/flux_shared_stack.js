function run(L,nmax,steps,seed,alpha=.075,mu=.02,lam=[1.83,1.795,1.70]){
let U=()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)/4294967296;};
let V=L**3,M=3*V,Q=[],id=(x,y,z)=>((x%L)*L+y%L)*L+z%L;
for(let x=0;x<L;x++)for(let y=0;y<L;y++)for(let z=0;z<L;z++)
for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let v=[x,y,z],p=[...v],q=[...v];p[i]++;q[j]++;Q.push([3*id(...v)+i,3*id(...p)+j,3*id(...q)+i,3*id(...v)+j]);}
let G=Array.from({length:5},(_,k)=>Math.exp(-alpha*(2*k-4))),a=new Int8Array(M),weight=new Float64Array(2*M),stack=new Int32Array(nmax),undoRatio=new Float64Array(nmax);
let w=0,n=0,e=0,switches=0,roundtrips=0,wide=false,grow=0,prune=0;let counts=Array.from({length:3},()=>Array.from({length:4},()=>new Int32Array(nmax+1))); 
function act(j,reverse=false){if(j<0)return;let [l,m,n,o]=Q[j>>1],d=(j&1?-1:1)*(reverse?-1:1);e+=4+2*d*(a[l]+a[m]-a[n]-a[o]);a[l]+=d;a[m]+=d;a[n]-=d;a[o]-=d;}
function reset(){a.fill(0);for(let x=0;x<L;x++)for(let k=0;k<w;k++)a[3*id(x,k,0)]=1;e=w*L;}
let burn=Math.floor(steps/10);
for(let i=0;i<steps;i++){let u=U();
if(u<.1){if(!n){let w2=Math.floor(3*U());switches+=(w!==w2&&i>=burn);w=w2;reset();}}
else if(u<.55){if(n<nmax){let dia=M-mu*e,t=dia;for(let j=0;j<M;j++){
let [l,m,n,o]=Q[j],p=a[l],q=a[m],r=a[n],s=a[o],x=p+q-r-s;
let b=(p<1&&q<1&&r>-1&&s>-1)?G[4+x]:0,c=(p>-1&&q>-1&&r<1&&s<1)?G[4-x]:0;weight[2*j]=b;weight[2*j+1]=c;t+=b+c;}
let ratio=t/M/lam[w];if(U()<ratio){let r=U()*t-dia,j=-1;if(r>=0){j=0;for(;j<weight.length-1&&r>=weight[j];j++)r-=weight[j];}
act(j);stack[n]=j;undoRatio[n]=ratio;n++;grow++;}}}
else if(n&&U()*undoRatio[n-1]<1){n--;act(stack[n],true);prune++;}
if(i<burn)continue;if(n===nmax)wide=true;if(n===0&&wide){roundtrips++;wide=false;}
counts[w][Math.min(3,Math.floor(4*(i-burn)/(steps-burn)))][n]++;
}
let ans=[];for(let n of [...new Set([0,Math.floor(nmax/2),nmax])]){let C=counts.map(q=>q.map(b=>b[n])), totals=C.map(u=>u.reduce((x,y)=>x+y)),logR=totals.map((x,w)=>Math.log(x/totals[0])+n*Math.log(lam[w]/lam[0]));ans.push({n,totals,logR,blocks:C});}
return {L,nmax,steps,lambda:lam,switches,roundtrips,grow,prune,ans};
}
for(let [l,n,s,a,lam] of [[2,80,117,.075,[1.8307,1.7959,1.6993]],[2,80,709,.075,[1.8307,1.7959,1.6993]],[3,80,117,.2,[1.755,1.75,1.73]],[4,80,117,.227,[1.75,1.748,1.743]]])console.log(JSON.stringify(run(l,n,3000000,s,a,.02,lam)));
