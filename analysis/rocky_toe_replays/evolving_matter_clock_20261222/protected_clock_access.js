console.log(JSON.stringify((()=>{
// Concatenated ternary secret sharing: exact Z-record distinguishability of clock inputs.
function code(l,j){if(l===0)return [[j]];let words=[];for(let a=0;a<3;a++){let blocks=[0,1,2].map(i=>code(l-1,(a+i*j)%3));for(let x of blocks[0])for(let y of blocks[1])for(let z of blocks[2])words.push([...x,...y,...z]);}return words;}
const out=[];for(let l=1;l<=2;l++){let N=3**l,ws=[0,1,2].map(j=>code(l,j));let first=N+1,minimal=0,detected=0,tested=0;
 for(let mask=0;mask<1<<N;mask++){let idx=Array.from({length:N},(_,i)=>i).filter(i=>mask>>i&1),hist=ws.map(w=>{let h=new Map();for(let row of w){let s=idx.map(i=>row[i]).join('');h.set(s,(h.get(s)??0)+1);}return h;});let equal=Array.from(hist[0]).every(([k,n])=>hist[1].get(k)===n&&hist[2].get(k)===n)&&hist.every(h=>h.size===hist[0].size);
 let disjoint=hist.every((h,i)=>hist.every((g,j)=>i===j||Array.from(h.keys()).every(k=>!g.has(k))));
 if(!equal&&!disjoint)throw Error('partial leakage: not authorized structure');
 if(disjoint){detected++;if(idx.length<first){first=idx.length;minimal=0;}if(idx.length===first)minimal++;}
 tested++;
 }
 if(first!==2**l||minimal!==3**(2**l-1))throw Error('min support');
 out.push({l,N,statesPerLogical:ws[0].length,tested,detected,minimum: first,minimumSupports:minimal});
}return out;
})(),null,2));
