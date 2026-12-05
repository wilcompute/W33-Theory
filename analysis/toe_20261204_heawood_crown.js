// Exact finite flat-geometry graph certificate.
const f=[0,1713,3060,3426,4524,5993,6725,7335,9048,9658,10390,11859,12957,13323,14670,16383];
const wt=x=>{let n=0;for(;x;x&=x-1)n++;return n};
const a=f.map(x=>f.map(y=>+(wt(x^y)===6)));
const left=[0,...f.filter(x=>wt(x)===8)],right=f.filter(x=>!left.includes(x));
if(left.length!==8||right.length!==8)throw Error('partition');
for(const x of f)for(const y of f){
 const cross=left.includes(x)!==left.includes(y);
 if((wt(x^y)===6)!==(cross&&y!==(x^16383)))throw Error('crown');
}
const result={vertices:16,degree:7,edges:56,partition:[left,right],missing_matching:left.map(x=>[x,x^16383]),adjacency_spectrum:[[7,1],[-7,1],[1,7],[-1,7]],laplacian_spectrum:[[0,1],[14,1],[6,7],[8,7]],antipodal_quotient:"K8",scope:"Distance-six effective transition graph; not Q4. Uncontrolled kinetic amplitude at leading order -180 t^6/kappa^5 for equal genus penalty, no encoded-data transport."};
console.log(JSON.stringify(result,null,2));
