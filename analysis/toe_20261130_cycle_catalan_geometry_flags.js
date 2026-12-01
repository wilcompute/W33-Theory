function exact(){
const gcd=(a,b)=>b?gcd(b,a%b):a, bin=(n,k)=>{let v=1n;for(let j=1;j<=k;j++)v=v*BigInt(n-k+j)/BigInt(j);return v};
const cycles=Array.from({length:28},(_,i)=>i+3).map(L=>{let a=bin(2*L-2,L-1),b=2n**BigInt(L-1),g=gcd(a,b);return {L,numerator:String(a/g),denominator:String(b/g)}});
let fact=1;const geometry=[];for(let r=1;r<=20;r++){fact*=r;if(r>=2)geometry.push({redundant_flags:r,leading_tunneling_over_Delta_at_fixed_norm_ratio_point1:fact*(.1/r)**r/3})}
return {cycle_coefficients:cycles,geometry_flag_scaling:geometry}
}
console.log(JSON.stringify(exact(),null,2));
