const fs=require('node:fs'),path=require('node:path');
const [base,cert]=process.argv.slice(2);
process.env.ALL_EXTRACT='1';process.env.OUTGOING='1';
const match='   totals[1].cat=';
const source=fs.readFileSync(base,'utf8');
if(source.split(match).length!==2)throw Error('wrong base source');
const block=fs.readFileSync(path.join(__dirname,'terminal_block.txt'),'utf8');
const code=source.replace(match,()=>block+'\n'+match);
process.argv=[process.argv[0],base,cert,'--extract'];
const print=console.log;console.log=s=>{
 const v=JSON.parse(s).results.map((x,i)=>({stage:i+1,...x.faults[1].terminal}));
 const sums={};for(const out of v)for(const k of ['terminalEvents','offlineRejects','acceptedTerminal','legacyOverlaps','nontrivialResidual','conflicts','lateInvisible'])sums[k]=(sums[k]??0)+out[k];
 const n=+(process.env.ROUND||3);
 const expected={1:[746380,403004,343376,110358,69690,7140,31392],
  2:[1492760,806008,686752,103152,31392,0,31392],
  3:[2239140,1209012,1030128,134244,31392,0,31392]}[n];
 if(expected&&JSON.stringify(Object.values(sums))!==JSON.stringify(expected))throw Error(JSON.stringify(sums));
 if(n===2&&(sums.terminalEvents!==1492760||sums.conflicts))throw Error(JSON.stringify(sums));
 print(JSON.stringify({sums,stages:v},null,2));
};eval(code);
