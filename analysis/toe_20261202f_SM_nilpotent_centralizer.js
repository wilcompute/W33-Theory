"use strict";
const calc=function calc(){
 let roots=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)for(let s of [-2,2])for(let t of [-2,2]){let r=Array(8).fill(0);r[i]=s;r[j]=t;roots.push(r)}
 for(let i=0;i<256;i++){let r=Array.from({length:8},(_,j)=>i>>j&1?-1:1);if(r.filter(x=>x<0).length%2===0)roots.push(r)}
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),Y=[-2,-2,-2,3,3,0,0,0],sm=r=>r[0]===r[1]&&r[1]===r[2]&&r[3]===r[4]&&dot(r,Y)===0,su5=r=>r.slice(0,5).every(x=>x===r[0]),e6=r=>r[5]===r[6]&&r[6]===r[7];
 let C=roots.filter(sm),D=roots.filter(su5),E=roots.filter(e6),CE=E.filter(sm),DE=E.filter(su5);
 if(C.length!==20||D.length!==20||E.length!==72||CE.length!==2||DE.length!==2||C.some(r=>!su5(r)))throw Error("roots");
 // A4 simple chain among centralizer roots by exact dot products.
 let chain=null;function search(a){if(a.length===4){chain=a;return true}for(let r of C){if(a.every((s,j)=>dot(s,r)===(j===a.length-1?-4:0))&&search([...a,r]))return true}return false}
 search([]);if(!chain)throw Error("A4");
 const R=new Map(C.map(r=>[r.join(","),r]));for(let i=0;i<4;i++)for(let j=i;j<4;j++){let r=chain.slice(i,j+1).reduce((s,r)=>s.map((x,i)=>x+r[i]),Array(8).fill(0));if(!R.has(r.join(","))||!R.has(r.map(x=>-x).join(",")))throw Error("A4 span")}
 return {root_count:roots.length,E6_roots:E.length,centralizer_SM_E8:{roots:C.length,cartan:5,dim:25},centralizer_SU5_E8:{roots:D.length,cartan:4,dim:24},centralizer_SM_E6:{roots:CE.length,cartan:3,dim:5},centralizer_SU5_E6:{roots:DE.length,cartan:2,dim:4},centralizer_A4_simple_roots_doubled:chain,extra_center:Y,scope:"Regular standard SU5 and SM embedding. Every nilpotent E8 element fixed by SM is fixed by SU5; any number of minimal orbit moment map VEVs cannot have exactly SM stabilizer. No assertion about other fields, nonstandard embedding or quantum order parameters."}
};
console.log(JSON.stringify(calc(),null,2));
