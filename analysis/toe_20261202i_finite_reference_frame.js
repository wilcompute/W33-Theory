"use strict";
const calc=function calc(){
 const G=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)if(new Set([a,b,c]).size===3)G.push([a,b,c]);const idx=g=>G.findIndex(h=>h.every((v,i)=>v===g[i])),mul=(a,b)=>idx(G[b].map(i=>G[a][i])),inv=(a,i)=>G[a].indexOf(i),n=18;
 const dec=z=>[Math.floor(z/3),z%3],enc=(g,i)=>3*g+i;
 const gauge=(z,h)=>{const [g,i]=dec(z);return enc(mul(h,g),G[h][i])};
 const dress=(z,i)=>{const [g,j]=dec(z);return enc(g,G[g][i[inv(g,j)]])};
 const a=[1,0,2],b=[0,2,1];let one=0,two=0;
 function swap(z,w){const [g,i]=dec(z),[h,j]=dec(w);return [enc(g,G[g][inv(h,j)]),enc(h,G[h][inv(g,i)])]}
 for(let z=0;z<n;z++)for(let h=0;h<6;h++)for(let o of [a,b]){if(dress(gauge(z,h),o)!==gauge(dress(z,o),h))throw Error("gauge");one++}
 for(let z=0;z<n;z++)for(let w=0;w<n;w++){let [s,t]=swap(z,w),[u,v]=swap(s,t);if(u!==z||v!==w)throw Error("involution");for(let h=0;h<6;h++)for(let k=0;k<6;k++){const [u,v]=swap(gauge(z,h),gauge(w,k));if(u!==gauge(s,h)||v!==gauge(t,k))throw Error("two");two++}}
 // W_ij = equal superposition of 36 distinct basis elements. Swap maps W_ij to W_ji.
 for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(let g=0;g<6;g++)for(let h=0;h<6;h++){const [a,b]=swap(enc(g,G[g][i]),enc(h,G[h][j]));if(a!==enc(g,G[g][j])||b!==enc(h,G[h][i]))throw Error("encoded")}
 const spectrum=[];for(let violations=0;violations<=2;violations++){let refs=violations===0?1:violations===1?10:25;for(let [s,m] of [[-1,3],[1,6]])spectrum.push({energy:s+4*violations,multiplicity:m*refs})}
 return {group:"S3",one_site_dimension:n,two_site_dimension:n*n,one_site_checks:one,two_site_checks:two,physical_dimension:9,penalty:4,spectrum,scope:"Exact finite nonabelian reference-frame encoding. Dressed swap is gauge invariant, gauge violation gap 2 between physical band and first unphysical band. No spontaneous reference frames, gravitational constraint or propagating graviton."}
};
console.log(JSON.stringify(calc(),null,2));
