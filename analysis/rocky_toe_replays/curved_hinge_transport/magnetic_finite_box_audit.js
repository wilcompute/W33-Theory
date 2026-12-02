console.log(JSON.stringify((()=>{
const mod=(x,L)=>((x%L)+L)%L;
const popLsb=x=>x&(-x);
function basis(xs){const b=new Map();for(let x of xs)while(x){let p=popLsb(x);if(b.has(p))x^=b.get(p);else{b.set(p,x);break;}}return b;}
function inspan(x,b){while(x){let p=popLsb(x);if(!b.has(p))return false;x^=b.get(p);}return true;}
function toric(L){
 const bit=(x,y,a)=>1n<<BigInt(2*(mod(x,L)+L*mod(y,L))+a);
 let z=[],x=[],full=0n;
 for(let i=0;i<L;i++)for(let j=0;j<L;j++){
  z.push(bit(i,j,0)^bit(i,j+1,0)^bit(i,j,1)^bit(i+1,j,1));
  x.push(bit(i,j,0)^bit(i-1,j,0)^bit(i,j,1)^bit(i,j-1,1));
  full|=bit(i,j,0)|bit(i,j,1);
 }
 const box=(i,j,r)=>{let s=0n;for(let a=0;a<r;a++)for(let b=0;b<r;b++)s|=bit(i+a,j+b,0)|bit(i+a,j+b,1);return s};
 const rank_test=(checks,s)=>{
   let c=full^s,globalRank=basis(checks).size;
   return [globalRank-basis(checks.map(x=>x&c)).size,basis(checks.filter(x=>(x&c)===0n)).size];
 };
 return {z,x,bit,box,rank_test};
}
let trials=0, first=[];
for(let L=5;L<=15;L++) {
 const {x,z,box,rank_test}=toric(L);
 for(let r=1;r<L;r++)for(const [a,b] of [[0,0],[L-2,L-1]])for(const c of [x,z]){
   const [gl,lo]=rank_test(c,box(a,b,r));
   if(gl!==lo||gl!==(r-1)**2)throw Error(JSON.stringify({L,r,a,b,gl,lo}));
   trials++;
 }
 first.push([L,(L-2)**2]);
}
const L=13,{z,bit,rank_test}=toric(L);
let ring=0n, loop=0n;
for(let s=0;s<8;s++)ring^=bit(2+s,2,0)^bit(2+s,10,0)^bit(2,2+s,1)^bit(10,2+s,1);
for(let s=0;s<L;s++)loop^=bit(s,2,0);
if(!inspan(ring,basis(z))||inspan(loop,basis(z)))throw Error('bad counterexample');
const ringRanks=rank_test(z,ring);
if(ringRanks[0]!==1||ringRanks[1]!==0)throw Error('bad annulus ranks');
let geom=0,maxSlack=-Infinity;
for(let p=1;p<=32;p++)for(let q=1;q<=32;q++){
 const r=p+q+8;
 for(let dx=-q+1;dx<=p-1;dx++)for(let dy=-q+1;dy<=p-1;dy++){
  const w=Math.max(p-1,dx+q+2)-Math.min(0,dx-3)+1;
  const h=Math.max(p-1,dy+q+2)-Math.min(0,dy-3)+1;
  maxSlack=Math.max(w-r,h-r,maxSlack); if(w>r||h>r)throw Error('collar');
  geom++;
 }
}
let max={v:0,r:0};
for(let r=10;r<=2048;r++){
 let val=0;
 for(let q=1;q<r-8;q++){let p=r-q-8;val+=(r/p)**16 * q**-20;}
 if(val>max.v)max={v:val,r};
}
return {trials,first,ringRanks,noncontractibleZInStabilizer:false,geom,maxWidthMinusBound:maxSlack,log2MaxConvolution:Math.log2(max.v),maxConvolutionAt:max.r};


})(),null,2));
