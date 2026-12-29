import assert from "node:assert/strict";
let data=[];
for(let m=1;m<=16;m++){
 const target=(1<<m)-1;let images=new Set(),reversible=new Set();
 for(let x=0;x<=target;x++){
  const save=target^x;
  images.add(x|target);
  reversible.add((x|target)*(1<<m)+save);
  assert.equal(target^save,x);
 }
 assert.equal(images.size,1);assert.equal(reversible.size,2**m);
 data.push({m,preimageCount:2**m,imageCount:1,minimumRecordDimension:2**m,minimumRecordBits:m,verifiedReversible:reversible.size});
}
console.log(JSON.stringify(data,null,2));
