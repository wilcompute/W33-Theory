// Node.js, no dependencies
const assert=(x,msg)=>{if(!x)throw Error(msg)};
const n=17,c=1,r=1;
let direct=0, maxCrossResidual=0, maxSplit=0, maxMatchedResidual=0;
for(let i=0;i<n;i++)for(let j=0;j<n;j++)for(let k=0;k<n;k++){
 const p=[i,j,k].map(x=>2*Math.PI*x/n),u=p.map(x=>1-Math.cos(x)),s=p.map(Math.sin);
 const photon=2*c*c*u.reduce((a,b)=>a+b,0);
 const wilson=c*c*s.reduce((a,b)=>a+b*b,0)+r*r*u.reduce((a,b)=>a+b,0)**2;
 const six=c*c*s.reduce((a,b)=>a+b*b,0)+c*c*u.reduce((a,b)=>a+b*b,0);
 const cross=2*c*c*(u[0]*u[1]+u[0]*u[2]+u[1]*u[2]);
 maxCrossResidual=Math.max(maxCrossResidual,Math.abs(wilson-photon-cross));
 maxMatchedResidual=Math.max(maxMatchedResidual,Math.abs(six-photon));
 maxSplit=Math.max(maxSplit,wilson-photon);direct++;
}
assert(maxCrossResidual<1e-12&&maxMatchedResidual<1e-12,"dispersion");
// Pauli words: binary x/z masks. Orthogonality/anticommutation exact.
let gamma=[];
for(let j=0;j<3;j++) {gamma.push([1<<j,(1<<j)-1]);gamma.push([1<<j,((1<<j)-1)|(1<<j)]);}
const parity=x=>{let v=0;while(x){v^=x&1;x>>=1;}return v};
const ac=(a,b)=>parity((a[0]&b[1])^(a[1]&b[0]));
let pairs=0;for(let i=0;i<6;i++)for(let j=i+1;j<6;j++){assert(ac(gamma[i],gamma[j])===1,"Clifford");pairs++;}
let words=new Set();for(let s=0;s<64;s++){let x=0,z=0;for(let j=0;j<6;j++)if(s>>j&1){x^=gamma[j][0];z^=gamma[j][1];}words.add(x+8*z)}
assert(words.size===64,"irreducibility");
// A gauged hop on an oriented edge x->y transports E->E-1, qx->qx-1, qy->qy+1.
// Gauss Gx=E-qx, Gy=-E-qy for two vertex one edge. Exact integer rotor control.
let gauss=0, recoil=0;
for(let e=-5;e<=5;e++)for(let qx=0;qx<=1;qx++)for(let qy=0;qy<=1;qy++){
 if(qx!==1||qy!==0)continue;
 let a=e-qx,b=-e-qy,ep=e-1;
 assert(a===ep && b===-ep-1,"Gauss");gauss++;
 assert(ep*ep!==e*e,"electric recoil");recoil++;
}
console.log(JSON.stringify({direct,maxCrossResidual,maxMatchedResidual,maxSplit,pairs,distinctCliffordWords:words.size,gauss,recoil},null,2));