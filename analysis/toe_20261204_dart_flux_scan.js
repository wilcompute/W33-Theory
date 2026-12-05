const fs=require('fs');
function scan(D){
 const R=n=>Array.from({length:n},(_,i)=>i),E=(l,h,s)=>-R(l/2).reduce((z,k)=>z+Math.sqrt(1+2*h*h+2*h*h*Math.cos((2*Math.PI*k+2*Math.PI*s/3)/(l/2))),0);
 let rows=[];for(let h of [.03,.1,.2,.5,1,2,5,10]){
  let e0=7*E(6,h,0),best=null,bestFlat=null,cases=0;
  for(let p of D.partitions){let ls=p.lengths,F=ls.length,energies=ls.map(l=>R(3).map(s=>E(l,h,s)));
   for(let k=0;k<3**(F-1);k++){let s=R(F-1).map(i=>Math.floor(k/3**i)%3);s.push((3-s.reduce((a,b)=>a+b,0)%3)%3);cases++;if(F===7&&s.every(x=>!x))continue;let de=s.reduce((v,x,i)=>v+energies[i][x],0)-e0;
   if(F===7){if(!bestFlat||de<bestFlat.gap)bestFlat={gap:de,s}}else if(!best||de<best.gap)best={gap:de,ls,s}
   }
  }if(best.gap<=0||bestFlat.gap<=0)throw Error("gap");
  rows.push({h,nonflat:best,flat_excited:bestFlat,assignments:cases});
 }return rows;
}
console.log(JSON.stringify(scan(JSON.parse(fs.readFileSync(0,'utf8'))),null,2));
