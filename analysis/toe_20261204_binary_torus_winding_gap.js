// Standalone Node.js replay
function run(){
 const R=n=>Array.from({length:n},(_,i)=>i),assert=(x,m)=>{if(!x)throw Error(m)},mod=x=>(x%3+3)%3;
 // Transfer trace with charge register. T_ii=3, T_ij=1. Sum over all binary words, weighted by cyclic runs.
 function traceCounts(a){
  let result=[0,0,0],D=a.length;
  for(let start=0;start<2;start++){
   let p=[[0,0,0],[0,0,0]];p[start][mod(a[0]*start)]=1;
   for(let i=1;i<D;i++){
    let q=[[0,0,0],[0,0,0]];
    for(let u=0;u<2;u++)for(let v=0;v<2;v++)for(let z=0;z<3;z++)q[v][mod(z+a[i]*v)]+=p[u][z]*(u===v?3:1);
    p=q;
   }
   for(let u=0;u<2;u++)for(let z=0;z<3;z++)result[z]+=p[u][z]*(u===start?3:1);
  }
  return result;
 }
 let ladder=[];
 for(let d=2;d<=11;d++){
  let D=d+1,n=2**D-1,expected=n*(4**d-2**d)/6,minimum=Infinity,deg=0,first=[],hist={},max=0;
  for(let code=1;code<3**d;code++){
   let a=R(d).map(i=>Math.floor(code/3**i)%3);a.push(mod(-a.reduce((s,x)=>s+x,0)));let z=traceCounts(a);
   assert(z[1]===z[2]&&z.reduce((s,x)=>s+x,0)===4**D+2**D,"trace");
   let B=n*(z[1]+z[2])/6;assert(Number.isInteger(B),"integer");
   if(B<minimum){minimum=B;deg=0;first=[]}
   if(B===minimum){deg++;if(first.length<4)first.push(a)}
   hist[B]=(hist[B]||0)+1;max=Math.max(max,B);
  }
  assert(minimum===expected&&deg===2*D,"gap and multiplicity");
  let total=n*(4**D+2**D-2*3**D)/6;
  ladder.push({dimension:d,vertices:n,characters:3**d,missing_triangles:total,minimum_bad:minimum,multiplicity:deg,gap:1.5*minimum,normalized_gap:1.5*minimum/total,max_bad:max,distinct_eigenvalues:Object.keys(hist).length+1,first,histogram:d<=7?hist:undefined});
 }
 return {ladder,scope:"Exact weighted missing-triangle translation Laplacian on abstract F3^d winding register; nonlocal global flux model, not a local Maxwell action. Integer arithmetic verified through d=11."};
}
console.log(JSON.stringify(run(),null,2));
