function modular(){
 const H=r=>{let p=(1+r)/2;return -p*Math.log(p)-(1-p)*Math.log(1-p)};
 let rows=[];for(let [a,b,c] of [[.3,.4,.5],[.5,.5,.5],[.1,.2,.9],[.4,.4,0]])for(let s of [1,-1]){let r=Math.hypot(a,b,c),cmi=H(a)+H(b)-H(r)-Math.log(2),J=2*s*c*Math.atanh(a)*Math.atanh(b);if(cmi<0)throw Error("SSA");rows.push({a,b,c:s*c,CMI_nats:cmi,modularCommutator:J,minimumEigenvalue:(1-r)/8})}return rows;
}
console.log(JSON.stringify(modular(),null,2));
