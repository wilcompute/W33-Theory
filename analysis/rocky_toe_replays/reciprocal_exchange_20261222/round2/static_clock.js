console.log(JSON.stringify((()=>{
// counterflow of two rails via two internally flagged swap layers
let checks=0;
for(let N=3;N<=101;N++){
 const U=(kind,j,f)=>f===0?[1-kind,j,1]:[1-kind,(j+(kind===1?1:-1)+N)%N,0];
 const enc=([kind,j,f])=>(kind*N+j)*2+f;
 let out=new Set();
 for(let k=0;k<2;k++)for(let j=0;j<N;j++)for(let f=0;f<2;f++){
 const x=U(k,j,f);out.add(enc(x));const y=U(...x);
 const delta=(f===0?(k===0?1:-1):(k===0?-1:1));
 if(y[0]!==k||y[1]!==((j+delta+N)%N)||y[2]!==f)throw Error("flagged cycle");checks++;
 }if(out.size!==4*N)throw Error("not reversible");
}
return {rings:99,checks};
})(),null,2));
