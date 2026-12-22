console.log(JSON.stringify((()=>{
// Verified cat parity bridge, single-Pauli control with ideal postcheck.
const dims=[...Array(11).fill(2),2,2,2,4,4,4],gates=[];
for(let i=0;i<11;i++)gates.push(['prep',i]);gates.push(['H',0]);
for(let i=1;i<6;i++)gates.push(['cx',0,i]);
for(let i=0;i<5;i++){gates.push(['cx',i,6+i],['cx',i+1,6+i],['flag',6+i]);}
for(let i=0;i<6;i++)gates.push(['cp',i,11+i]);
for(let i=0;i<6;i++)gates.push(['read',i]);
function calc(loc,err){
 const x=dims.map(()=>0),z=dims.map(()=>0);let rejected=false,flip=0;
 for(let j=0;j<gates.length;j++){let [op,a,b]=gates[j];
 if(op==='H')[x[a],z[a]]=[z[a],x[a]];
 else if(op==='cx'){x[b]^=x[a];z[a]^=z[b];}
 else if(op==='cp'){z[a]^=x[b]%2;z[b]=(z[b]+dims[b]/2*x[a])%dims[b];}
 // measurement faults are inserted before consumption; other location errors after.
 if(j===loc)for(let [i,xx,zz] of err){x[i]=(x[i]+xx)%dims[i];z[i]=(z[i]+zz)%dims[i];}
 if(op==='flag'&&x[a])rejected=true;
 if(op==='read')flip^=z[a];
 }
 // Physical data error modulo measured product P = Z2^{1} on point, Z4^{2} on line.
 let min=6;for(let t=0;t<2;t++){let w=0;for(let i=11;i<17;i++)w+=+(x[i]!==0||((z[i]-t*dims[i]/2+dims[i])%dims[i]!==0));min=Math.min(min,w);}
 return {rejected,flip,min};
}
let total=0,flagged=0,local=0,clean=0,readout=0;
for(let j=0;j<gates.length;j++){let [op,a,b]=gates[j],sites=b===undefined?[a]:[a,b],errs=[[]];for(let i of sites)errs=errs.flatMap(e=>Array.from({length:dims[i]**2},(_,r)=>[...e,[i,r%dims[i],Math.floor(r/dims[i])]]));
 for(let e of errs){if(e.every(t=>!t[1]&&!t[2]))continue;total++;let r=calc(j,e);if(r.rejected){flagged++;continue;}if(r.min>1)throw Error('accepted spread');if(r.min===1)local++;else if(r.flip)readout++;else clean++;}
}
return {locations:gates.length,total,flagged,acceptedLocalRejectedByIdealSyndrome:local,acceptedReadoutRejectedByRepetition:readout,clean,allAcceptedWeightAtMostOneModuloP:true};
})(),null,2));
