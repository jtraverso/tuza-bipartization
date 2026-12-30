const binomial=Array.from({length:20},()=>Array(20).fill(0))
for(let n=0;n<=19;n++){
  binomial[n][0]=1
  for(let t=1;t<=n;t++)binomial[n][t]=(binomial[n-1]?.[t-1]??0)+(binomial[n-1]?.[t]??0)
}
const choose=(n,k)=>k>=0&&k<=n?binomial[n][k]:0
const independentCosts=new Map()
function independentNumberBound(n,e,d,goal,start){
  let upper=start
  for(let a=1;a<=upper;a++){
    const w=n-a
    if(w<d)return a-1
    const crossMin=Math.max(a*d,e-w*(w-1)/2)
    const crossMax=Math.min(a*w,e,2*e-w*d)
    const possible=Array(Math.max(0,crossMax+1)).fill(true)
    for(let t=0;t<=(w>>1);t++){
      const key=[n,a,d,t].join(',')
      if(!independentCosts.has(key)){
        const f=Array(w+1).fill(0)
        for(let k=d;k<=w;k++)for(let j=0;j<=k;j++)
          f[k]+=choose(k,j)*choose(w-k,t-j)*Math.min(j,k-j)
        let dp=Array(a*w+1).fill(-1)
        dp[0]=0
        for(let v=0;v<a;v++){
          const next=Array(a*w+1).fill(-1)
          for(let c=v*d;c<=v*w;c++)if(dp[c]>=0)
            for(let k=d;k<=w;k++)next[c+k]=Math.max(next[c+k],dp[c]+f[k])
          dp=next
        }
        independentCosts.set(key,dp)
      }
      const upperCross=independentCosts.get(key)
      const same=choose(w-2,t-2)+choose(w-2,t)
      const total=choose(w,t)
      let any=false
      for(let c=crossMin;c<=crossMax;c++)if(possible[c]){
        if((e-c)*same+upperCross[c]<goal*total)possible[c]=false
        else any=true
      }
      if(!any)return a-1
    }
  }
  return upper
}
const fs=require('node:fs')
const rows=fs.readFileSync(process.argv[2]??require('node:path').join(__dirname,'order19-anchored.txt'),'utf8').trim().split(/\n/).map(x=>x.trim().split(/\s+/).map(Number))
const counts={}
for(const [n,r,e,...ds] of rows)for(const d of ds){
 const a=independentNumberBound(n,e,d,2*r+1,n)
 counts[a]=(counts[a]||0)+1
 console.log(r,e,d,a)
}
console.log(counts)
