function predictive(){
 const color=(i,j)=>Math.floor(i/3)===Math.floor(j/3)?Math.floor(i/3):i%3,output=m=>{let a=Array.from({length:9},(_,i)=>i).filter(i=>m>>i&1);return a.length===0?"none":a.length===1?"one":a.length===2?"flag"+color(...a):"overflow"};
 let stages=[],prev=null,weights=[1];
 for(let t=0;t<=9;t++){let map=new Map(),classes=[],ids=[];for(let m=0;m<2**t;m++){let sig=Array.from({length:2**(9-t)},(_,s)=>output(m+(s<<t))).join(",");if(!map.has(sig)){map.set(sig,classes.length);classes.push({representative:m,members:[],signature:sig})}let j=map.get(sig);classes[j].members.push(m);ids[m]=j}
 let transitions=null;if(prev){transitions=prev.classes.map(c=>[ids[c.representative],ids[c.representative+(1<<(t-1))]]);let next=Array.from({length:classes.length},()=>[0,0]);for(let i=0;i<transitions.length;i++)for(let b=0;b<2;b++)next[transitions[i][b]][b]+=weights[i];weights=next.map(x=>Math.max(...x))}
 let first=new Set();for(let i=0;i<t;i++)first.add(Array.from({length:9-t},(_,j)=>color(i,t+j)).join(","));
 stages.push({t,predictiveClasses:classes.length,reversibleStates:weights.reduce((s,x)=>s+x,0),firstEventClasses:first.size,weights:weights.slice(),transitions,classes:classes.map(({representative,members,signature})=>({representative,members:members.length,...(t===9?{output:signature}:{})}))});prev={classes,ids}}
 return {stages,finalOutputCounts:Object.fromEntries(stages.at(-1).classes.map(c=>[c.output,c.members])),maxPredictive:Math.max(...stages.map(s=>s.predictiveClasses)),maxReversible:Math.max(...stages.map(s=>s.reversibleStates)),notes:"All 512 input strings, with none/one/overflow explicitly distinguished. Time-indexed deterministic machine. Reversible update for each known input bit, external bit retained; recurrence gives exact minimal reachable states per residual class. Does not include input/clock storage or coherent quantum implementation."};
}
console.log(JSON.stringify(predictive(),null,2));
