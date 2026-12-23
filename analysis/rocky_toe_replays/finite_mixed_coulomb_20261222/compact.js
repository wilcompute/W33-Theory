// GF(2) rank replay of finite mixed-current constraint on 4D cubic torus L=2 × tetrahedron boundary S².
const assert=(x,m)=>{if(!x)throw Error(m)};
const X=[];for(let dim=0;dim<=4;dim++){const a=[];for(let x=0;x<16;x++)for(let mask=0;mask<16;mask++)if(mask.toString(2).replaceAll('0','').length===dim)a.push({x,mask});X.push(a);}
const Y=[];for(let dim=0;dim<=2;dim++){const a=[];for(let mask=1;mask<16;mask++)if(mask.toString(2).replaceAll('0','').length===dim+1)a.push(mask);Y.push(a);}
const cells=[];for(let k=0;k<=6;k++){let a=[];for(let i=0;i<=4;i++){let j=k-i;if(j<0||j>2)continue;for(let x of X[i])for(let y of Y[j])a.push({x:x.x,m:x.mask,y,i,j});}cells.push(a)}
const id=c=>c.x+':'+c.m+':'+c.y;
const mkmap=a=>new Map(a.map((c,i)=>[id(c),i]));
function boundary(c){let a=[];for(let i=0;i<4;i++)if(c.m&(1<<i)){a.push({...c,m:c.m^(1<<i),i:c.i-1});a.push({...c,x:c.x^(1<<i),m:c.m^(1<<i),i:c.i-1});}
if(c.j>0)for(let i=0;i<4;i++)if(c.y&(1<<i))a.push({...c,y:c.y^(1<<i),j:c.j-1});return a;}
function bRows(rows,columns){let idx=mkmap(columns);return rows.map(c=>{let r=0n;for(let b of boundary(c))r^=1n<<BigInt(idx.get(id(b)));return r;});}
function rank(rows){let piv=new Map;
for(let r of rows)while(r){let p=r.toString(2).length-1;let old=piv.get(p);if(old===undefined){piv.set(p,r);break;}r^=old;}return piv.size;}
const b1=bRows(cells[1],cells[0]),b2=bRows(cells[2],cells[1]),b3=bRows(cells[3],cells[2]);
function xorRows(coeff,rows){let out=0n,n=0;while(coeff){if(coeff&1n)out^=rows[n];coeff>>=1n;n++;}return out;}
assert(b2.every(r=>xorRows(r,b1)===0n)&&b3.every(r=>xorRows(r,b2)===0n),'boundary square');
const mixed3=cells[3].filter(c=>c.j>0);
const mixed=bRows(mixed3,cells[2]);
const rb2=rank(b2),rm=rank(mixed);
const quotient=cells[2].length-rb2-rm;
assert(rb2===285&&rm===495&&quotient===52,'product quotient');
const baseRankD1=64-15-4,baseQuotient=96-baseRankD1;
assert(quotient===baseQuotient+1,'Kunneth');
const N=27360, lambda0=.4660290651;
const result={X_cells:X.map(a=>a.length),Y_cells:Y.map(a=>a.length),product_cells:cells.map(a=>a.length),rank_d1:rb2,rank_mixed_d2:rm,allowed_n_classes:quotient,base_n_classes:baseQuotient,internal_flux_classes:1,Guth_diagonal_beta_cutoff:1/(.168*N),example_gaussian_perimeter_coeff_at_betaMix1:(1-1/N)/(2*lambda0)};
console.log(JSON.stringify(result,null,2));