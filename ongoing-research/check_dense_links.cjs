'use strict'
const fs=require('node:fs'), path=require('node:path')
const assert=require('node:assert/strict')
const read=name=>fs.readFileSync(path.join(__dirname,name),'utf8').replace(/\r\n/g,'\n')
const input=read('intervals19-21.txt').trim().split('\n').map(s=>s.split(' ').map(Number))
function verify(label,rows,expected){
  for(let n=19;n<=21;n++){
    const a=rows.filter(x=>x[0]===n)
    const stats=[a.length,a.reduce((s,x)=>s+x.length-3,0),Math.max(...a.map(x=>x[2]))]
    console.log(label,n,stats)
    assert.deepEqual(stats,expected[n-19])
  }
}
verify('input',input,[[99,554,118],[186,1398,136],[244,2218,154]])
// Apply the written exclusions, with the order-20 dependencies checked
// before the seven profiles at order 21.
const list=[]
for(let n of [19,20,21]){
  if(n===21)for(const [o,r,e,...degrees] of list)if(o===20){
    assert(e<136)
    if(e===135 || (e===134 && r<=25))assert(Math.max(...degrees)<=10)
    if(e===132 && r<=24)assert(Math.max(...degrees)<12)
  }
  for(const [o,r,e,...ds] of input)if(n===o){
    const keep=ds.filter(d=>{
      const K=e-2*r-1
      if(n===19 && d>=10 && e>=112 && e-r>=95 && K<=79)return false
      if(n===19 && d>=8 && e>=115 && e-r>=95 && K<=75)return false
      if(n===20 && d===12 && r>=23 && e>=130 && e-r>=107 && K<=85)return false
      if(n===21 && e===154 && ((d===12 && [31,32].includes(r)) || (d===13 && r===32)))return false
      if(n===21 && e===153 && [30,31].includes(r) && [13,14].includes(d))return false
      return true
    })
    if(keep.length)list.push([n,r,e,...keep])
  }
}
verify('written',list,[[91,532,115],[182,1380,135],[242,2211,153]])
// Each order uses the completed list at the preceding order.
const C=n=>n*(n-1)/2,T=n=>C(n)>>1,shapes=new Map()
  // Tutte--Berge. Merge the even components into one odd component.
  function barriers(k,m,h) {
    let id = (k*12+m)*24+h
    if (shapes.has(id)) return shapes.get(id)
    let out=[]
    for (let a=0; a<=m; a++) {
      function add(parts) {
        let costs=[]
        for (let p of parts) for(let t=0;t<p;t++) costs.push(t)
        costs.sort((x,y)=>x-y)
        while(costs.length<k) costs.push(costs.length)
        let z=0
        out.push(costs.map(x=>z+=x))
      }
      // Generate the parts in increasing order.
      function visit(left,count,first,parts) {
        if (!count) return left ? undefined : add(parts)
        for(let j=first; j*count<=left; j+=2)
          if(j+a-1>=h) visit(left-j,count-1,j,[...parts,j])
      }
      visit(k-a,k-2*m+a,1,[])
    }
    shapes.set(id,out)
    return out
  }

  // Any t vertices in a graph with maximum cut K must span at least this many edges.
  function need(n,e,d,K,t) {
    let R=n-t, b=Math.max(0, Math.ceil((t*d-K)/2),e-K-C(R))
    for(let j=1;2*j<R;j++) {
      let x=(R-j)*(R-1-2*j), y=2*j*(R-j), h=K*R*(R-1)
      b=Math.max(b,Math.ceil((x*t*d+y*e-h)/(2*x+y)),
                  Math.ceil((y*e-h)/y))
    }
    return b
  }


const out=[]
function possible(n,r,e,d){
  const K=e-2*r-1
  function allowed(k,H){
    const j=k>>1,E=e-k-j
    if(e-r-k<=T(n-1)||out.some(([o,s,f,...ds])=>o===n-1&&f===E&&s<=r-j&&ds.some(u=>u>=d-2&&(k===d||u<=d))))return true
    if(j===0)return false
    const h=Math.max(0,k+d-n)
    return barriers(k,j-1,h).some(z=>z.every((b,i)=>{
      const t=i+1,R=n-t
      const P=Math.min(t,R-1+(R%2))*Math.floor(R/2)
      if(t===k&&e-k-b>(R-1)*H)return false
      let L=Math.max(t*d,2*e-R*H)-2*b
      for(let j=1;2*j<R;j++){
        if((R-j)*(R-1-2*j)*L+2*j*(R-j)*(e-b)>K*R*(R-1))return false
      }
      return b>=need(n,e,d,K,t)&&2*b+K+R*H>=2*e&&b>=e-r-C(R)-t*R+P
    }))
  }
  for(let H=n-1;H*n>=2*e;H--)if(allowed(H,H)&&allowed(d,H))return true
  return false
}
for(const [n,r,e,...ds] of list){
 let ok=ds.filter(d=>possible(n,r,e,d))
 if(ok.length)out.push([n,r,e,...ok])
}
verify('transfer',out,[[91,532,115],[177,1339,135],[241,2184,153]])
for(const [n,e] of [[19,116],[20,136],[21,154]]){
  assert(2*(e-T(n))>=Math.floor(e*(C(n)-Math.floor(n*n/4))/C(n)))
}
const result=out.map(x=>x.join(' ')).join('\n')+'\n'
if(process.argv[2]==='--write')fs.writeFileSync(path.join(__dirname,'open19-21.txt'),result)
assert(result===read('open19-21.txt'))
console.log('PASS: dense exclusions and transfer')
