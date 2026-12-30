'use strict'
const fs=require('node:fs'), path=require('node:path')
const root=path.resolve(process.argv[2])
const mode=process.argv[3]
const childHigh=mode==="--order19-child-high"
const childLow=mode==="--order19-child-low"
const anchored=mode==="--order19-anchored"
const refinedLater=mode==="--order19-refined-later"
const refined16=mode==="--order19-refined-16"
const refined17=mode==="--order19-refined-17"
const refined18=mode==="--order19-refined-18"
const refined19=mode==="--order19-refined-19"
const refinedChildren=mode==="--order19-refined-children"
const combined=anchored||refinedLater||refined16||refined17||refined18||refined19||refinedChildren||mode==="--order19-combined"
const deeperPivots=combined||mode==="--order19-deeper-pivots"
const twoPivots=mode==="--order19-two-pivot"||deeperPivots
const deep19=childHigh||childLow
const joint19=combined||mode==="--order19-joint"||deep19
const color19=joint19
const spectrum19=mode==="--order19-spectrum"||joint19||twoPivots
const order19=mode==="--order19"||spectrum19
const parity19=mode==="--order19-parity"
const extended=order19||parity19
const hash=require('node:crypto').createHash('sha256')
function read(file,dir=root){
  const text=fs.readFileSync(path.join(dir,file),'utf8').replace(/\r\n/g,'\n')
  hash.update(file+'\n'+text)
  return text
}
function rows(file,dir){return read(file,dir).trim().split(/\r?\n/).map(l=>l.split(/\s+/).map(Number))}
const prof=rows('orden17/prof11.txt')
const facts=[]
const pattern=/for\(int b=(\d+);b<=105;b\+\+\)need\[N\]\[d\]\[(\d+)\]\[b\]=(\d+);/g
for(let [,b,e,s] of read('reserve13.c').matchAll(pattern))facts.push([13,+e,s-1,-1,b-1])
if(facts.length!==152)throw Error('Boundary at 13')
for(let n=13;n<=16;n++)for(let [e,s,b,d] of rows('orden17/facts/p17.'+n))facts.push([n,e,s,d,b])
for(let f of ['o18.15','order18-fifteen.15','order18-core.14','order18-57.15','order18-60.15','order18-later.14','order18-proposed.15']){
  for(let [e,s,b,d] of rows(f,__dirname)){
    if(d===5&&((e===50&&f==='order18-later.14')||(e===51&&f==='order18-core.14')))continue
    facts.push([+f.slice(-2),e,s,d,b])
  }
}
if(facts.length!==1160||prof.length!==945) throw Error('Unexpected input sizes')
const digest=hash.digest('hex')
if(digest!=='8ace1c963f0f5409c2fda4bdb62965b77434c4a2cd86593f4ce85249a37fe173')
  throw Error("Unexpected inputs")
// Integer bounds on degrees, matching sizes and a single common child.
// No graph generation. All masks use at most 22 bits.
function run(input, orders, depth=17, exactChildren=deep19, robustLinks=false) {
  const C = n => n*(n-1)/2, T = n => C(n)>>1
  const U = (k,m) => Math.min(C(k), Math.max(C(2*m+1), C(m)+m*(k-m)))
  const min = mask => 31-Math.clz32(mask&-mask), max = mask => 31-Math.clz32(mask)
  const all = n => (1<<n)-1
  const base = [], facts = new Map(), cache = new Map(), shapes = new Map()
  for(let e=0;e<=55;e++) base[e]=Array(19).fill(-1)
  for(let [e,r,b] of input.prof)for(let s=r;s<=18;s++)base[e][s]=Math.max(base[e][s],b)
  const index = (n,e,s,d) => ((n*256+e)*80+s)*24+d+1
  for (const [n,e,s,d,b] of input.facts) for(let r=0;r<=s;r++) {
    let id = index(n,e,r,d)
    facts.set(id, Math.min(b, facts.get(id)??999))
  }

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
        const bound=costs.map(x=>z+=x)
        bound.parts=parts
        bound.separator=a
        out.push(bound)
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

  const anchoredRows=new Map()
  // For a set S of t vertices and a fixed pivot, the coefficients give the
  // expected crossing count times scale. Try both placements of the pivot.
  function cutRows(n,t,k,at){
    const id=((n*24+t)*24+k)*24+at
    if(anchoredRows.has(id))return anchoredRows.get(id)
    const R=n-1-t,g=k-at, rows=[]
    if(R>=2){
      const scale=R*(R-1)
      for(let p=0;p<R;p++){
        const u=(R-p)*(R-1), w=2*p*(R-p)
        const pivot=Math.max(at*scale+p*g*(R-1),(R-p)*g*(R-1))
        rows.push([u-w,2*u-w,w,u,pivot-u*at-w*g,scale])
      }
    }
    anchoredRows.set(id,rows)
    return rows
  }
  function anchoredNeed(n,e,K,t,k,degreeSum){
    let answer=0
    for(const [a,b,w,,c,scale] of cutRows(n,t,k,t))
      if(a>=0)answer=Math.max(answer,Math.ceil((a*degreeSum+w*e+c-K*scale)/b))
    return answer
  }
  // Any t vertices in a graph with maximum cut K must span at least this many edges.
  function need(n,e,d,K,t,D=n-1) {
    const degreeSum=extended ? Math.max(t*d,2*e-(n-t)*D) : t*d
    let R=n-t, b=Math.max(0, Math.ceil((degreeSum-K)/2),e-K-C(R))
    for(let j=1;2*j<R;j++) {
      let x=(R-j)*(R-1-2*j), y=2*j*(R-j), h=K*R*(R-1)
      b=Math.max(b,Math.ceil((x*degreeSum+y*e-h)/(2*x+y)),
                  Math.ceil((y*e-h)/y))
    }
    return b
  }

  function solve(n,e,s,B,d) {
    if(e<0||s<0||2*e<n*d||e>C(n)||d>=n) return 0
    s=Math.min(s,Math.floor(e/3))
    if (B<0) B=-1
    if (B>=Math.floor(e*(C(n)-Math.floor(n*n/4))/C(n))) return 0
    if (e-s>T(n) && B>=2*s && (n<=18||e-3*s>=T(n)-(n==21?27:23))) return 0
    if (n===11) return base[e][s]<=B ? 0 : all(n)&~all(d)
    if (n>=16) {
      let diff=e-3*s-(((n-1)**2)>>2)
      if(diff>=1 && B>=s+ +(diff===1)) return 0
    }
    if (e>Math.floor(n*n/4)+2*s) return 0
    let key=index(n,e,s,d)
    if ((facts.get(key)??999)<=B || (facts.get(key-d-1)??999)<=B) return 0
    let id=key*128+B+1
    if(cache.has(id)) return cache.get(id)
    let K=e-B-1, req=[0], candidates=0, edges=0, triangles=0, options=[]
    for(let k=d; k<n; k++) {
      if(anchored&&n>=16){
        req=[0]
        for(let t=1;t<=k;t++)req[t]=Math.max(need(n,e,d,K,t),anchoredNeed(n,e,K,t,k,t*d))
      }
      let h=Math.max(0,k+d-n), g=Math.min(k>>1,h)
      for(let t=req.length;t<=k;t++) req[t]=need(n,e,d,K,t)
      while(g<(k>>1) && !barriers(k,g,h).some(z=>z.every((x,i)=>x>=req[i+1]))) g++
      let steps=[], ce=k>>1, ct=ce
      for(let j=0;j<=Math.min(s,k>>1);j++) {
        let E=e-k-j, b=B-(k>>1)-j+ +(2*j===k&&j%2===1)
        let hi=Math.min(k>d?d:n-2,Math.floor(2*E/(n-1)))
        let group=[],lowest=n
        for(let u=Math.max(0,d-1- +(j>0));u<=hi;u++){
          let c=solve(n-1,E,s-j,b,u)
          if(c){group.push(c);lowest=Math.min(lowest,u)}
        }
        if(!group.length) break
        if(lowest>=d) ce=Math.min(ce,j-1)
        if(j&&lowest>d-2) ct=Math.min(ct,j-1)
        steps.push(group)
      }
      if(g<steps.length){
        candidates|=1<<k
        if(g<=ce) edges|=1<<k
        if(g<=Math.min(ce,ct)) triangles|=1<<k
        options[k]={g,steps}
      } else if(k===d) break
    }
    function possible(k){
      let {g,steps}=options[k], L=n-1-k
      function test(j,c,full=false){
        let f=candidates&c
        let u=candidates&(c<<1)&(k===d?edges:-1)
        let v=candidates&(c<<2)&(k===d?triangles:-1)
        let a=k-2*j,b=2*j
        if(L&&!f||a&&!u||b&&!v) return false
        if(k>d && !(((L?f:0)|(a?u:0)|(b?v:0)) & (1<<d))) return false
        let low=a*min(u)+b*min(v), high=a*max(u)+b*max(v)
        let S=2*e-k
        if(low+L*min(f)>S || high+L*max(f)<S) return false
        if(full && Math.max(low,S-L*max(f))>K+2*U(k,j))return false
        return true
      }
      for(let j=0;j<=g;j++) if(!steps[j].some(c=>test(j,c))) return false
      for(let j=g;j<steps.length;j++) if(steps[j].some(c=>test(j,c,true))) return true
      return false
    }
    let old
    do {
      old=candidates
      for(let k=d;k<n;k++) if((candidates>>k)&1 && !possible(k)) {
         candidates^=1<<k
         if(k===d)break
      }
    }while(candidates!==old && ((candidates>>d)&1))
    let result=(candidates>>d)&1?candidates:0
    cache.set(id,result)
    return result
  }
  const lifts=new Map()
  function twoVertexLift(a,b,t,adj,p,q){
    const key=[a,b,t,+adj,p,q].join(',')
    if(lifts.has(key))return lifts.get(key)
    let result=0
    for(let c=0;c<=t;c++)for(let i=c;i<=c+a-t;i++)for(let j=c;j<=c+b-t;j++){
      const crossingA=Math.max(0,p-(i>>1)-((a-i)>>1))
      const crossingB=Math.max(0,q-(j>>1)-((b-j)>>1))
      const place=Math.min(i+j+Number(adj),i+b-j,a-i+j,a-i+b-j+Number(adj))
      result=Math.max(result,place+p+q-crossingA-crossingB)
    }
    lifts.set(key,result)
    return result
  }
  const pairs=new Map()
  const colorCaps=new Map()
  const convexSum=(count,sum,fn)=>{
    const q=Math.floor(sum/count), rem=sum%count
    return (count-rem)*fn(q)+rem*fn(q+1)
  }
  const egp=(count,edges)=>Math.max(0,Math.ceil((edges-Math.floor(count*count/4))/2))
  function splitPacking(n,k,z,y,missing,slack,hasCompleteAnchor){
    const b=n-k
    if(!k)return egp(b-Number(hasCompleteAnchor),y)
    if(k-(k%2===0?1:0)>b)return egp(k,z)+egp(b-Number(hasCompleteAnchor),y)
    const columns=b-Number(hasCompleteAnchor)
    if(columns===0)return egp(k,z)
    const q=k-1-b-slack
    const losses=2*(k-1)*missing-convexSum(columns,missing,t=>t*(t-1))
                   -convexSum(k,missing,m=>m*Math.max(0,m+q))
    const pack=Math.max(0,Math.ceil((2*b*z-losses)/(2*b)))
    return pack+egp(b-Number(hasCompleteAnchor),y)+egp(k,z-pack)
  }
  function reservedColorPacking(first,second,z,y,missing,slack,m){
    // first contains the bases of the triangles already reserved at the pivot.
    const xBound=egp(first,z-m), yBound=egp(second,y)
    if(first<2)return m+xBound+yBound
    const fromFirst=second ? Math.max(0,Math.ceil((
      2*second*(z-m)-2*(first-1)*missing
      +convexSum(second,missing,t=>t*(t-1))
      +convexSum(first,missing,q=>q*Math.max(0,q+first-second-2-slack))
      +Math.max(0,missing-(first-2*m)*second)
    )/(2*Math.max(second,first-1-Number(first%2===0))))) : 0
    let result=m+fromFirst+egp(first,z-m-fromFirst)+yBound
    if(second>=2&&first>0){
      const fromSecond=Math.max(0,Math.ceil((
        2*first*y-2*(second-1)*missing
        +convexSum(first,missing,t=>t*(t-1))
        +convexSum(second,missing,q=>q*Math.max(0,q+second-first-1-slack))
      )/(2*Math.max(first,second-Number(second%2===0)))))
      result=Math.max(result,m+fromSecond+egp(second,y-fromSecond)+xBound)
    }
    return result
  }
  function capViaColors(n,e,s,B,k,m){
    if(!color19||!(n===19||exactChildren&&n===18))return U(k,m)
    const key=[n,e,s,B,k,m].join(',')
    if(colorCaps.has(key))return colorCaps.get(key)
    const b=n-k, yCap=C(b-1)
    let cap=-1
    for(let z=U(k,m);z>=Math.max(m,B+1-yCap);z--){
      for(let y=Math.max(0,B+1-z);y<=yCap;y++){
        const missing=k*b-(e-z-y)
        if(missing<0||missing>k*(b-1)||e-z-y<k)continue
        const slack=z+y-B-1
        if(splitPacking(n,k,z,y,missing,slack,true)>s)continue
        // In the reverse orientation the pivot is isolated on its side.
        // Its zero internal degree can only make the generic bound weaker.
        if(splitPacking(n,b,y,z,missing,slack,false)>s)continue
        if(reservedColorPacking(k,b-1,z,y,missing,slack,m)>s)continue
        cap=z
        break
      }
      if(cap>=0)break
    }
    colorCaps.set(key,cap)
    return cap
  }
  function refine(n,e,s,B,d) {
    let mask=solve(n,e,s,B,d)
    if (!mask) return null
    s=Math.min(s,Math.floor(e/3))
    B=Math.max(-1,B)
    let key=index(n,e,s,d)*128+B+1
    if(pairs.has(key))return pairs.get(key)
    let rec={minimum:d,lo:Array(n).fill(99),hi:Array(n).fill(-1)}
    let K=e-B-1, req=[0], D=[],info=[]
    for(let k=d;k<n;k++) if(mask&(1<<k)){
      D.push(k)
      if (n<depth){
        rec.lo[k]=0;rec.hi[k]=k>>1
        continue
      }
      let h=Math.max(0,k+d-n),g=Math.min(k>>1,h)
      if(anchored){
        req=[0]
        for(let t=1;t<=k;t++)req[t]=Math.max(need(n,e,d,K,t),anchoredNeed(n,e,K,t,k,t*d))
      }
      for(let t=req.length;t<=k;t++)req[t]=need(n,e,d,K,t)
      while(g<(k>>1) && !barriers(k,g,h).some(z=>z.every((x,i)=>x>=req[i+1]))) g++
      let st=[]
      for(let j=0;j<=Math.min(s,k>>1);j++){
        let E=e-k-j, b=B-(k>>1)-j+ +(2*j===k&&j%2===1)
        let hi=Math.min(k>d?d:n-2,Math.floor(2*E/(n-1)))
        let ar=[]
        for(let u=Math.max(0,d-1- +(j>0));u<=hi;u++){
          let child=refine(n-1,E,s-j,b,u)
          if(child)ar.push(child)
        }
        if(!ar.length)break
        st.push(ar)
      }
      if(k==d&&st.length<=g){pairs.set(key,null);return null}
      info.push([k,g,st])
    }
    if(n<depth){pairs.set(key,rec);return rec}
    let {lo,hi}=rec

    // A role is relative to a fixed maximum matching in the link of v.
    // The four bits mean outside, isolated, exposed but not isolated, covered.
    const types=[]
    for(const [k,g,steps] of info) {
      for(let m=g; m<steps.length; m++) {
        if(capViaColors(n,e,s,B,k,m)>=0&&capViaColors(n,e,s,B,k,m)+C(n-k-1)>B)
          types.push({k,m,steps,id:types.length,live:true,ar:[]})
      }
    }

    function fits(child,l,M,loss) {
      return child.lo[l]<=M && child.hi[l]>=M-loss
    }
    function allows(v,w,role) {
      const {m,steps}=v, {k:l,m:M}=w
      for(let j=0;j<=m;j++) {
        const children=steps[j]
        if(role===8 && j && !children.some(c=>fits(c,l-2,M,j+1)))return false
        if(role!==8 || j<m) {
          const loss=role===2 ? 0 : j+ +(role>=4)
          if(!children.some(c=>fits(c,l- +(role>1),M,loss)))return false
        }
      }
      return true
    }

    const linkFloors=new Map()
    function linkFloor(k,removed){
      if(!robustLinks||k<2)return 0
      const id=k*16+removed
      if(linkFloors.has(id))return linkFloors.get(id)
      const h=Math.max(0,k+d-n-Number(removed>0))
      const req=Array.from({length:k},(_,i)=>need(n,e,d,K,i+1)-Math.min(removed,(i+1)>>1))
      let result=Math.min(k>>1,h)
      while(result<(k>>1)&&!barriers(k,result,h).some(z=>z.every((x,i)=>x>=req[i])))result++
      linkFloors.set(id,result)
      return result
    }
    const pivotCache=new Map()
    function twoVertexCompatible(v,w,t,adj){
      const first=v.id<=w.id?v:w, second=v.id<=w.id?w:v
      const key=[first.id,second.id,t,+adj].join(',')
      if(pivotCache.has(key))return pivotCache.get(key)
      const a=v.k-Number(adj),b=w.k-Number(adj)
      const outsideCost=v.k+w.k-Number(adj)
      const bothAbove=v.k>d&&w.k>d
      function children(p,q,commonTriangle){
        const E=e-outsideCost-p-q
        const upper=s-p-q-commonTriangle
        if(upper<0)return false
        const loss=(t>0?2:1)+(t>0?Number(p>0)+Number(q>0):Number(p+q>0))
        const low=Math.max(0,d-loss)
        const hi=Math.min(bothAbove?d:n-3,Math.floor(2*E/(n-2)))
        const budget=B-twoVertexLift(a,b,t,adj,p,q)
        for(let u=low;u<=hi;u++){
          if(deeperPivots ? refine(n-2,E,upper,budget,u) : solve(n-2,E,upper,budget,u))return true
        }
        return false
      }
      function scan(m,M,aa,bb,z,reverse){
        m=Math.max(0,m,linkFloor(aa-z,0))
        M=Math.max(0,M)
        for(let p=m;p>=0;p--){
          const lost=Math.min(p,(t-z)>>1)
          const second=Math.max(0,M-lost,linkFloor(bb-z,lost))
          for(let q=second;q>=0;q--)if(!children(reverse?q:p,reverse?p:q,z))return false
        }
        return true
      }
      // The last parameter records which pivot's matching is reserved first.
      const loss=Number(adj&&t>0)
      let ok=scan(v.m-loss,w.m-loss,a,b,0,false)&&scan(w.m-loss,v.m-loss,b,a,0,true)
      if(ok&&adj&&t>0){
        ok=scan(v.m-1,w.m-2,a,b,1,false)&&scan(w.m-1,v.m-2,b,a,1,true)
      }
      pivotCache.set(key,ok)
      return ok
    }
    for(const v of types) {
      const {k,m}=v, Y=n-1-k, f=C(Y)+U(k,m)-B-1
      for(const w of types) {
        const {k:l,m:M}=w, t=l-1
        const high=Math.min(k-1,l-1,U(k,m)-m+1,U(l,M)-M+1)
        let bits=0
        if(Y && l<n-1 && allows(v,w,1))bits|=1
        if(k>2*m && l+k<=n && C(t)-U(t,M)<=f && allows(v,w,2))bits|=2
        if(m && M && high>=Math.max(1,l+k-n) &&
            C(t-high)-U(t-high,M-1)<=f && allows(v,w,8)) {
          bits|=8
          if(k>2*m && allows(v,w,4))bits|=4
        }
        if(twoPivots&&n===19&&bits){
          if(bits&1){
            let ok=false
            for(let t=Math.max(0,k+l-(n-2));t<=Math.min(k,l)&&!ok;t++)
              ok=twoVertexCompatible(v,w,t,false)
            if(!ok)bits&=~1
          }
          if(bits&2&&!twoVertexCompatible(v,w,0,true))bits&=~2
          if(bits&12){
            let ok=false
            for(let t=Math.max(1,k+l-n);t<=high&&!ok;t++)
              ok=twoVertexCompatible(v,w,t,true)
            if(!ok)bits&=~12
          }
        }
        v.ar.push(bits)
      }
    }
    for(const v of types)for(const w of types) {
      const reverse=w.ar[v.id]
      v.ar[w.id]&=(reverse&3) | (reverse&8 ? 12 : 0)
    }

    // Spectra record exact totals with separate flags for the two minima.
    function extendSpectrum(spectrum, candidates, multiplicity) {
      for(let j=0;j<multiplicity;j++){
        const next=[0n,0n,0n,0n]
        for(const [degree,flags] of candidates)for(let f=0;f<4;f++)
          next[f|flags]|=spectrum[f]<<BigInt(degree)
        spectrum=next
      }
      return spectrum
    }

    function degreeSumCap(t,z,pivot=-1) {
      const R=n-t
      let upper=K+2*z
      for(let j=1;2*j<R;j++){
        const A=(R-j)*(R-1-2*j), D=2*j*(R-j)
        const rhs=K*R*(R-1)-D*e+(2*A+D)*z
        if(!A){if(rhs<0)return -1;continue}
        upper=Math.min(upper,Math.floor(rhs/A))
      }
      if(anchored&&pivot>=0)for(const [a,b,w,,c,scale] of cutRows(n,t,pivot,t)){
        const rhs=K*scale+b*z-w*e-c
        if(a<0)continue
        if(a===0){if(rhs<0)return -1;continue}
        upper=Math.min(upper,Math.floor(rhs/a))
      }
      return upper
    }
    function pivotDegreeCap(k,z){
      let bound=K+2*z
      if(!anchored)return bound
      bound=degreeSumCap(k,z,k)
      // On the other side, degreeSum(Y)=2e-k-degreeSum(N) and
      // e(Y)<=e-degreeSum(N)+z. Substitute in the same cut identity.
      const far=n-1-k
      for(const [a,b,w,u,c,scale] of cutRows(n,far,k,0)){
        const rhs=K*scale-a*(2*e-k)+b*(e+z)-w*e-c
        bound=Math.min(bound,Math.floor(rhs/u))
      }
      return bound
    }
    function groupSpectrum(roles, count, cap, exactTotal, flags, linkOptions=null, pivot=-1) {
      const nTotal=BigInt(exactTotal), mask=(1n<<(nTotal+1n))-1n
      let near=[0n,0n,0n,0n]
      if(linkOptions===null){
        near[flags]=1n
        for(let a=1;a<4;a++)near=extendSpectrum(near,roles[a],count[a])
      }else{
        for(const {parts,separator,groupTypes} of linkOptions){
          let dp=Array.from({length:count[1]+1},()=>[0n,0n,0n,0n])
          dp[0][flags]=1n
          let size=0,edges=0
          for(const p of parts){
            size+=p
            edges+=C(p)
            const prefixCap=joint19 ? Math.min(degreeSumCap(size,edges,pivot),exactTotal) : exactTotal
            if(prefixCap<0){ dp=[]; break }
            const prefixMask=(1n<<BigInt(prefixCap+1))-1n
            const [exposed,covered]=groupTypes.get(p)
            const old=dp
            dp=Array.from({length:count[1]+1},()=>[0n,0n,0n,0n])
            for(let a=0;a<=count[1];a++)if(old[a].some(x=>x!==0n)){
              let full=extendSpectrum(old[a],covered,p)
              let partial=a<count[1] ? extendSpectrum(extendSpectrum(old[a],covered,p-1),exposed,1) : null
              for(let f=0;f<4;f++){
                dp[a][f]|=full[f]&prefixMask
                if(partial)dp[a+1][f]|=partial[f]&prefixMask
              }
            }
          }
                    if(dp.length){
            const withSeparator=extendSpectrum(dp[count[1]],roles[3],separator)
            for(let f=0;f<4;f++)near[f]|=withSeparator[f]
          }
        }
      }
      if(cap<0)return 0n
      const limitMask=(1n<<BigInt(1+Math.min(cap,exactTotal)))-1n
      near=near.map(x=>x&limitMask)
      if(!joint19){
        const all=extendSpectrum(near,roles[0],count[0])
        return (all[3]>>nTotal)&1n
      }
      const far=extendSpectrum([1n,0n,0n,0n],roles[0],count[0])
      const mirrored=far.map(row=>{
        let value=0n
        let src=row&mask
        // Reverse the meaningful range 0,...,exactTotal.
        for(let i=0;i<=exactTotal;i++){
          value=(value<<1n)|(src&1n)
          src>>=1n
        }
        return value
      })
      let support=0n
      for(let f=0;f<4;f++)for(let g=0;g<4;g++)
        if((f|g)===3)support|=near[f]&mirrored[g]
      return support
    }

    function possiblePair(v,D=n-1,alpha=n) {
      const {k,m,steps}=v, Y=n-1-k
      const partners=types.filter(w=>w.live&&w.k<=D&&v.ar[w.id])
      const limits = Array.from({length:k},(_,i)=>{
        const t=i+1, q=Math.floor(t/alpha), rem=t%alpha
        return Math.max(need(n,e,d,K,t,D),alpha*C(q)+rem*q,
                        anchored?anchoredNeed(n,e,K,t,k,Math.max(t*d,2*e-(n-t)*D)):0)
      })
      const exactSpectrum=spectrum19&&(n===19||exactChildren&&n===18)
      const oddGroups=m===(k>>1) ? null :
        barriers(k,m,Math.max(0,k+d-n)).filter(z=>z.every((a,i)=>a>=limits[i]))
      const caps = !extended ? [U(k,m)] : oddGroups===null ? [C(k)] :
          oddGroups.map(z=>z[k-1])
      if (!caps.length) return false
      const colorCap=capViaColors(n,e,s,B,k,m)
      const edgeCap=Math.min(colorCap,Math.max(...caps)), nearCap=pivotDegreeCap(k,edgeCap)
      let common=(1n<<BigInt(2*e-k+1))-1n
      for(let j=m;j>=0;j--) {
        const count=[Y,k-2*m,2*(m-j),2*j]
        const accepts=child=>{
          let lower=0,upper=0,hasMin=k===d,childHasMin=false,near=0,far=0
          const roleTypes=[[],[],[],[]]
          for(let a=0;a<4;a++)if(count[a]) {
            let low=n,high=-1
            for(const w of partners) {
              const bits=v.ar[w.id], l=w.k
              if(!(bits&[1,6,8,8][a]))continue
              const loss=a===1 && !(bits&4) ? 0 : j+ +(a>0)
              const childDegree=l-[0,1,1,2][a]
              if(!fits(child,childDegree,w.m,loss))continue
              if(childDegree===child.minimum)childHasMin=true
              if(exactSpectrum)roleTypes[a].push([l,+(l===d)+2*+(childDegree===child.minimum),w.m])
              low=Math.min(low,l)
              high=Math.max(high,l)
            }
            if(high===-1)return false
            lower+=count[a]*low
            upper+=count[a]*high
            if(a)near+=count[a]*low
            else far+=count[a]*high
            if(low===d)hasMin=true
          }
          if(!(hasMin && (!order19 || childHasMin) && lower<=2*e-k && upper>=2*e-k &&
                 Math.max(near,2*e-k-far)<=nearCap))return false
          if(!exactSpectrum)return true
          const roles=roleTypes.map(role=>role.map(([degree,flags])=>[degree,flags]))
          const flags=+(k===d), total=2*e-k
          if(j!==m||oddGroups===null)
            return groupSpectrum(roles,count,nearCap,total,flags)
          let support=0n
          for(const shape of oddGroups){
            const cap=Math.min(colorCap,shape[k-1]), a=shape.separator, missing=C(Y)+cap-B-1
            const groupTypes=new Map()
            for(const p of new Set(shape.parts)){
              const maxInside=a+p-1
              const compatible=role=>role.filter(([degree,,matching])=>{
                const outside=Math.max(0,degree-1-maxInside)
                if(outside>Y)return false
                // If degree-1>Y, there is a neighbor in the link, usable with the pivot.
                const reserve=+(degree-1>Y)
                return matching>=reserve && C(outside)-U(outside,matching-reserve)<=missing
              }).map(([degree,flags])=>[degree,flags])
              groupTypes.set(p,[compatible(roleTypes[1]),compatible(roleTypes[3])])
            }
            support|=groupSpectrum(roles,count,pivotDegreeCap(k,cap),total,flags,[{parts:shape.parts,separator:a,groupTypes}],anchored?k:-1)
            if(support&&!joint19)return true
          }
          return support
        }
        if(exactSpectrum&&joint19){
          let supported=0n
          for(const child of steps[j])supported|=BigInt(accepts(child))
          common&=supported
          if(!common)return false
        }else if(!steps[j].some(accepts))return false
      }
      return true
    }
    let changed=true
    while(changed && types.some(v=>v.live && v.k===d)) {
      changed=false
      for(const v of types)if(v.live && !possiblePair(v)) {
        v.live=false
        changed=true
      }
    }
    if(extended&&n===19) {
      function convex(items,total,fn){
        const q=Math.floor(total/items),rem=total%items
        return (items-rem)*fn(q)+rem*fn(q+1)
      }
      let alpha=8
      if(d<=10)for(let z=B+1;z<=45;z++){
        const D=z+90-e, slack=z-B-1
        if(D<0||D>9*(10-d))continue
        const gain=convex(9,D,t=>t*(t-1))+convex(10,D,m=>m*Math.max(0,m-slack))
        if(18*(e-90)+gain<=18*s)alpha=9
      }
      const saved=types.map(v=>v.live), retained=new Set()
      for (let D=Math.ceil(2*e/n);D<n;D++) {
        if(!types.some(v=>saved[v.id]&&v.k===D)) continue
        for(const v of types)v.live=saved[v.id]&&v.k<=D
        let changed
        do {
          changed=false
          for(const v of types)if(v.live&&!possiblePair(v,D,alpha)){v.live=false;changed=true}
        }while(changed && types.some(v=>v.live&&v.k===d) && types.some(v=>v.live&&v.k===D))
        if(types.some(v=>v.live&&v.k===d)&&types.some(v=>v.live&&v.k===D)){
          for(const v of types)if(v.live)retained.add(v.id)
        }
      }
      for(const v of types)v.live=retained.has(v.id)
    }
    rec.live=types.some(v=>v.live && v.k===d)
    if(rec.live)for(const {k,m,live} of types)if(live) {
      lo[k]=Math.min(lo[k],m)
      hi[k]=Math.max(hi[k],m)
    }
    let result=rec.live?rec:null
    pairs.set(key,result)
    return result
  }
  if(parity19) {
    const parent=refine(19,111,25,50,10)
    const types=Array.from({length:19},(_,k)=>[k,parent?.lo[k],parent?.hi[k]])
                    .filter(([,lo,hi])=>lo<=hi)
    const required=[[10,5,5],[12,6,6],[14,7,7],[16,8,8],[18,9,9]]
    if(JSON.stringify(types)!==JSON.stringify(required))throw Error("Parity parent types")
    const minima=[8,9,10].filter(d=>refine(18,96,20,41,d))
    if(JSON.stringify(minima)!=="[9]")throw Error("Parity child minima")
    console.log("PASS: even parent degrees, perfect matching, only odd child minimum")
    return null
  }
  const first=[],last=[]
  let priorRows=[]
  if(order19){
    const inputList=anchored?"order19-refined-later.txt":refinedLater?"order19-refined-16.txt":refined16?"order19-refined-17.txt":refined17?"order19-refined-18.txt":refined18?"order19-refined-19.txt":refined19?"order19-refined-children.txt":refinedChildren?"order19-combined.txt":combined?"order19-deeper-pivots.txt":deeperPivots?"order19-two-pivots.txt":twoPivots?"order19-next.txt":"after-two-layers.txt"
    const historical=fs.readFileSync(path.join(__dirname,inputList),"utf8").replace(/\r\n/g,"\n")
    const windowHash=require("node:crypto").createHash("sha256").update(historical).digest("hex")
    if(anchored&&windowHash!=="c9cf7e97b27eea8b1f3e966bfd6d5a1d94e51eb23e2b1dbbde1b06c53519e6c0")throw Error("Unexpected anchored-cut input list")
    if(refinedLater&&windowHash!=="a01a84d0350e79ff5b760f75eaa3b11142b45b320c3df784ccaf0066894903e6")throw Error("Unexpected lower-packing follow-up input list")
    if(refined16&&windowHash!=="c6f9318eacbeb323c188f318a11a223af9063e98a57d37163ecc3d9ece717075")throw Error("Unexpected packing-size-16 follow-up input list")
    if(refined17&&windowHash!=="3bd4ad585bfa790f6af16075feb162cea5a69f5a3a6e177e47fccd043ecbb893")throw Error("Unexpected packing-size-17 follow-up input list")
    if(refined18&&windowHash!=="28740907904c1522adaa1ad2aa6ccb9e3cddb490fa33d4f04a062082ad4cc7c4")throw Error("Unexpected packing-size-18 follow-up input list")
    if(refined19&&windowHash!=="b5df68dac45ec399f98fc78dfcfb742050f85a67cdce0bb2acede6feb45a6291")throw Error("Unexpected order-19 follow-up input list")
    if(refinedChildren&&windowHash!=="5c7bf7fccdf3d82bac2e75c2d98b01f09aecee97a49fb60ce26ed4fcb85f5016")throw Error("Unexpected refined-child input list")
    if(combined&&!refinedChildren&&!refined19&&!refined18&&!refined17&&!refined16&&!refinedLater&&!anchored&&windowHash!=="4c754333beb6b706f73ec3dc9c46edebed9c1c6b5e4daf79371a452e2b1a4f56")throw Error("Unexpected combined input list")
    if(deeperPivots&&!combined&&windowHash!=="2691346fb926acc16438239dd074f0c29aed0f4559841881c2f35692ffc90b06")throw Error("Unexpected deeper two-pivot input list")
    if(twoPivots&&!deeperPivots&&windowHash!=="019cf30566f4e9c242cefbc160162a2ded9a8c87ce2d9ad5a074cf19e0286f5d")throw Error("Unexpected two-pivot input list")
    if(!twoPivots&&windowHash!=="50cd6d985ba1fafc3b5ae7e7938ce705695becfa1991803f8f35d31c4b1a2f80")throw Error("Unexpected order 19 input list")
    priorRows=historical.trim().split("\n").map(row=>row.split(/\s+/).map(Number))
                        .filter(row=>row[0]===19)
  }
  if(anchored||refined16||refinedLater){
    const targets = anchored?[[24,111,9],[24,111,8],[24,110,7],[23,110,8],[23,109,7],[22,108,7],[22,108,6],[21,107,6],[20,113,10],[20,106,7],[20,106,6],[19,106,8],[19,105,6],[18,110,6],[18,105,7],[18,104,6]]:refinedLater?[[16,106,4],[16,107,5],[15,101,2],[15,102,3]]:[[16,102,2],[16,103,3]]
    for(const [r,e,d] of targets){
      if(!priorRows.some(row=>row[1]===r&&row[2]===e&&row.slice(3).includes(d)))throw Error("Missing target profile")
      if(solve(19,e,r,2*r,d)&&refine(19,e,r,2*r,d))throw Error(`Profile survived ${r},${e},${d}`)
      console.log(`Excluded ${r},${e},${d}`)
    }
    const reduced=priorRows.map(([n,r,e,...ds])=>[n,r,e,...ds.filter(d=>!targets.some(([s,f,g])=>r===s&&e===f&&d===g))])
    return {first:priorRows,last:reduced}
  }
  const priorProfiles=new Set(priorRows.flatMap(([n,r,e,...ds])=>ds.map(d=>[r,e,d].join(","))))
  for(const [n,start,end,from] of orders){

    for(let s=end;s>=start;s--)for(let e=Math.max(3*s,T(n)+s+1);e<=C(n);e++){
      if(refined17&&(s!==17||e!==106))continue
      if(refined18&&(s!==18||e!==107))continue
      if(refined19&&(s!==19||e<109||e>111))continue
      if(childHigh&&(s!==25||e<112||e>113))continue
      if(childLow&&(s!==14||e<100||e>101))continue
      const deg=[], survivors=[]
      for(let d=0;n*d<=2*e;d++)if((!order19||priorProfiles.has([s,e,d].join(",")))&&solve(n,e,s,2*s,d)) {
        deg.push(d)
        if(s<from || refine(n,e,s,2*s,d))survivors.push(d)
      }
      if(deg.length)first.push([n,s,e,...deg])
      if(survivors.length)last.push([n,s,e,...survivors])
    }
  }
  return {first,last}
}
const schedule=extended?[[19,14,25,14]]:[[19,13,26,23],[20,13,32,29],[21,15,50,33]]
function solveRefinedChildren(input){
  const upper=run(input,[[19,21,24,21]],17,true,false)
  const middle=run(input,[[19,16,20,16]],17,false,true)
  const carried=fs.readFileSync(path.join(__dirname,"order19-combined.txt"),"utf8")
                  .trim().split(/\r?\n/).map(row=>row.split(/\s+/).map(Number))
                  .filter(row=>row[0]===19&&row[1]<=15)
  return {first:[...upper.first,...middle.first,...carried],last:[...upper.last,...middle.last,...carried]}
}
function solveSelectedChildren(input,file,packing,firstEdge,lastEdge){
  const checked=run(input,[[19,packing,packing,packing]],17,true,false)
  const baseline=fs.readFileSync(path.join(__dirname,file),"utf8")
                   .trim().split(/\r?\n/).map(row=>row.split(/\s+/).map(Number))
  const last=baseline.flatMap(row=>row[1]===packing&&row[2]>=firstEdge&&row[2]<=lastEdge
    ? checked.last.filter(x=>x[2]===row[2]) : [row])
  return {first:baseline,last}
}
const result=anchored?run({prof,facts},schedule,17,true,true):(refined16||refinedLater)?run({prof,facts},schedule,17,true,false):
  refined17?solveSelectedChildren({prof,facts},"order19-refined-18.txt",17,106,106):
  refined18?solveSelectedChildren({prof,facts},"order19-refined-19.txt",18,107,107):
  refined19?solveSelectedChildren({prof,facts},"order19-refined-children.txt",19,109,111):
  refinedChildren?solveRefinedChildren({prof,facts}):run({prof,facts},schedule)
if(parity19) return
const {first,last}=result
const remaining=last.map(([n,r,e,...ds])=>[n,r,e,...ds.filter(d=>
    !(n===19 && d===10 && ((r===26 && e===116) || (r===25 && e>=112 && e<=115))))])
  .filter(row=>row.length>3)
const results=remaining.map(x=>x.join(" ")).join("\n")+"\n"
console.log("Normalized inputs",digest)
for(const [n] of schedule)for(const stage of [first,last,remaining]){
  const data=stage.filter(x=>x[0]===n)
  console.log(n,stage===first?"degree":stage===last?"matching":"after proof",data.length,data.reduce((a,x)=>a+x.length-3,0))
  console.log(data.slice(0,2).map(x=>x.join(" ")))
}

if(order19){
  const filename=anchored?"order19-anchored.txt":refinedLater?"order19-refined-later.txt":refined16?"order19-refined-16.txt":refined17?"order19-refined-17.txt":refined18?"order19-refined-18.txt":refined19?"order19-refined-19.txt":refinedChildren?"order19-refined-children.txt":combined?"order19-combined.txt":childHigh?"order19-child-high.txt":childLow?"order19-child-low.txt":
    joint19?"order19-joint.txt":deeperPivots?"order19-deeper-pivots.txt":twoPivots?"order19-two-pivots.txt":
    spectrum19?"order19-spectrum.txt":"order19-current.txt"
  if(process.argv[4]==="--write")fs.writeFileSync(path.join(__dirname,filename),results)
  if(results!==fs.readFileSync(path.join(__dirname,filename),"utf8").replace(/\r\n/g,"\n"))throw Error("Order 19 profile list mismatch")
  if(remaining.some(row=>row[1]===25&&row[2]===111))throw Error("Parity profile survived")
  console.log("PASS: order 19 profile list")
  return
}
for(const [n,r] of [[19,26],[20,30],[21,34]])
  if(remaining.some(x=>x[0]===n && x[1]>=r))throw Error("Upper range not covered")
if(process.argv[3]==="--write")fs.writeFileSync(path.join(__dirname,'intervals19-21.txt'),results)
if(results!==fs.readFileSync(path.join(__dirname,'intervals19-21.txt'),'utf8').replace(/\r\n/g,'\n'))throw Error("Profile list mismatch")
console.log("PASS: data for the two written proofs and remaining lists")
