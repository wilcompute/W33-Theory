function cubeTransfer(){
const R=n=>Array.from({length:n},(_,i)=>i),pc=x=>{let n=0;while(x){x&=x-1;n++}return n},assert=(x,m)=>{if(!x)throw Error(m||"assert")};
let masks=R(512).filter(x=>pc(x)===4),index=new Int16Array(512).fill(-1);masks.forEach((x,i)=>index[x]=i);let N=masks.length,mat=new Uint32Array(N*N*16),valid=0,trans=0,sh=(i,d)=>d===0?(i%3+1)%3+3*Math.floor(i/3):(i+3)%9,back=(i,d)=>d===0?(i%3+2)%3+3*Math.floor(i/3):(i+6)%9;
for(let h=0;h<2**18;h++){let plus=0,minus=0,ok=true;for(let i of R(9)){let d=0;for(let j=0;j<2;j++)d+=(h>>(2*back(i,j)+j)&1)-(h>>(2*i+j)&1);if(Math.abs(d)>1){ok=false;break}if(d===1)plus|=1<<i;if(d===-1)minus|=1<<i}if(!ok)continue;valid++;let wx=0,wy=0;for(let i of [0,3,6])wx+=h>>(2*i)&1;for(let i of [0,1,2])wy+=h>>(2*i+1)&1;let free=511^(plus|minus);for(let s=free;;s=(s-1)&free){let a=minus|s,b=plus|s,ia=index[a],ib=index[b];if(ia>=0&&ib>=0){mat[(ia*N+ib)*16+wx*4+wy]++;trans++}if(!s)break}}
let list=R(N*N).map(i=>R(16).filter(j=>mat[16*i+j]).map(j=>[j>>2,j&3,mat[16*i+j]])),count=0,nonzero=list.filter(a=>a.length).length;
for(let a=0;a<N;a++)for(let b=0;b<N;b++){let ab=list[a*N+b];if(!ab.length)continue;for(let c=0;c<N;c++){let bc=list[b*N+c];if(!bc.length)continue;let ca=(c*N+a)*16;for(let [x,y,m] of ab)for(let [u,v,n] of bc){let i=4-x-u,j=4-y-v;if(i>=0&&i<4&&j>=0&&j<4)count+=m*n*mat[ca+4*i+j]}}}
assert(Number.isSafeInteger(count));return {geometry:[3,3,3],longitudinalCut:4,transverseCuts:[4,4],winding:[-.5,-.5,-.5],sliceStates:N,validTransverseAssignments:valid,transitionMultiplicity:trans,nonzeroPairs:nonzero,physicalConfigurations:count,scope:"exact transfer trace, not spectral diagonalization; odd cross-section cannot have zero spin-half winding"}
}
console.log(JSON.stringify(cubeTransfer(),null,2));
