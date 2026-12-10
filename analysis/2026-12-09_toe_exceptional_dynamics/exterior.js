function exterior(){
const W=Array.from({length:64},(_,i)=>i).filter(i=>i.toString(2).replace(/0/g,"").length%2===0).map(i=>Array.from({length:6},(_,j)=>2*(i>>j&1)-1)),B=33,p=Array.from({length:6},(_,i)=>B**i),enc=v=>v.reduce((s,x,i)=>s+x*p[i],0),rho=[10,8,6,4,2,0],offset=enc(rho),ck=(x,m)=>{if(!x)throw Error(m)};
let A=new Map([[0,1]]);for(let w of W){let v=enc(w),T=new Map(A);for(let [k,n] of A)T.set(k+v,(T.get(k+v)||0)+n);A=T;}
ck([...A.values()].reduce((s,x)=>s+x,0)===2**32,"Fock");
let perms=a=>a.length?a.flatMap((x,i)=>perms(a.filter((_,j)=>j!==i)).map(p=>[x,...p])):[[]],shifts=[];
for(let v of perms(rho)){let parity=0;for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)parity^=Number(v[i]<v[j]);for(let s=0;s<64;s++)if(s.toString(2).replace(/0/g,"").length%2===0){let w=v.map((x,i)=>s>>i&1?-x:x);shifts.push([w,parity?-1:1]);}}
let irreps=[],tested=0,total=0n,byC={};
function test(l){tested++;let t=l.map((x,i)=>x+rho[i]),m=0;for(let [w,s] of shifts){let d0=t[0]-w[0],d1=t[1]-w[1],d2=t[2]-w[2],d3=t[3]-w[3],d4=t[4]-w[4],d5=t[5]-w[5];if(Math.max(Math.abs(d0),Math.abs(d1),Math.abs(d2),Math.abs(d3),Math.abs(d4),Math.abs(d5))>16)continue;m+=s*(A.get(d0+d1*p[1]+d2*p[2]+d3*p[3]+d4*p[4]+d5*p[5])||0);}
ck(m>=0,"negative multiplicity");if(!m)return;let num=1n,den=1n;for(let i=0;i<6;i++)for(let j=i+1;j<6;j++){num*=BigInt(t[i]**2-t[j]**2);den*=BigInt(rho[i]**2-rho[j]**2);}ck(num%den===0n,"dim");let dim=num/den,c=l.reduce((s,x,i)=>s+x*(x+2*rho[i]),0)/4;total+=BigInt(m)*dim;irreps.push({lambda2:l,m,dim:dim.toString(),casimir:c});byC[c]=(byC[c]||0)+m;}
function visit(l,par){if(l.length===5){for(let x=-l[4];x<=l[4];x+=2){let a=[...l,x];if(a[0]+a[1]<=16&&A.has(enc(a)))test(a);}return;}for(let x=par;x<=(l.length?l.at(-1):16);x+=2)visit([...l,x],par);}
visit([],0);visit([],1);ck(total===2n**32n,"dimension sum");return {weightSupport:A.size,tested,distinct:irreps.length,copies:irreps.reduce((s,r)=>s+r.m,0),total:total.toString(),byC,irreps,proof:"Aggregate exterior character product over all 32 chiral spinor weights, then coefficient of e^(lambda+rho) in Weyl-denominator times character gives irrep multiplicity. All doubled dominant weights tested with lambda1+lambda2<=16 and present in character. Weyl dimension product exact BigInt and full dimension checksum."};}
console.log(JSON.stringify(exterior(),null,2));
