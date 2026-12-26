// Enumerate triangle-free enlarged leaves by a maximum degree-sum edge.
// See FIFTEEN.md for the proof of the bounds on k and the cut cost.
#include <algorithm>
#include <bit>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
int pc(unsigned long long x){return popcount(x);}
int n,a,b,k,m,rr[5],g,q,f,costmin;
int A[40],B[40],types[40],x[5],y[5],na[40],loss[40],tA,tB,nn;
long long tries,cand,valid;
int cheap(){
    int best=100;
    for(int t=0;t<m;t++){
        int c=g;
        for(int i=0;i<k;i++)if(t>>i&1)c+=x[i]-pc(rr[i]&~t);else c+=y[i];
        best=min(best,c);
    }
    return best;
}

using M=unsigned long long;
M bit(int i){return 1ULL<<i;}
int cap,L,lo;
long long leaves=0,filtered=0,packing=0;
M G[40],omit[40],avail[40];
int req[40],suffix[41];
bool packs(const vector<M>& T,int s){
    if(!s)return true;
    for(int i=0;i+s<=int(T.size());i++){
        vector<M> keep;
        for(int j=i+1;j<int(T.size());j++)if(pc(T[i]&T[j])<2)keep.push_back(T[j]);
        if(packs(keep,s-1))return true;
    }
    return false;
}
// Exact degree-sum test followed by the witness and packing tests.
void finish(){
    ++leaves;
    int deg[40];
    for(int i=0;i<n;i++)deg[i]=pc(G[i]);
    for(int i=0;i<n;i++)for(M t=G[i]&(bit(i)-1);t;t&=t-1)if(deg[i]+deg[countr_zero(t)]>q)return;
    ++filtered;
    M thin[40]={},zero[40]={};
    for(int i=0;i<n;i++)for(M t=(bit(i)-1)&~G[i];t;t&=t-1){
        int j=countr_zero(t),c=pc(G[i]&G[j]);
        if(c<=cap)thin[i]|=bit(j);
        if(c==0)zero[i]|=bit(j);
    }
    vector<M> T;
    for(int i=0;i<n;i++)for(M v=thin[i];v;v&=v-1){
        int j=countr_zero(v);
        M z=G[i]&G[j],other=thin[i]&thin[j];
        if(!z)other&=zero[i]|zero[j];
        else if(pc(z)>1)other&=zero[i]&zero[j];
        for(;other;other&=other-1){
            int l=countr_zero(other);
            if(z&&(G[l]&(G[i]|G[j])&~z))continue;
            T.push_back(bit(i)|bit(j)|bit(l));
        }
    }
    if(int(T.size())<L)return;
    ++packing;
    for(int t=0;t<m;t++){
        int c=g;
        for(int i=0;i<k;i++)if(t>>i&1)c+=x[i]-pc(rr[i]&~t);else c+=y[i];
        if(c>lo)continue;
        M side=(bit(a)-1)|(M(t)<<q);
        for(M z:T)if(!(z&side)||!(z&~side))c+=2;
        if(c<=lo)return;
    }
    if(!packs(T,L))return;
    cout<<"OPEN "<<n<<" "<<f<<" "<<a<<" "<<b<<" "<<k<<endl;
    for(int i=0;i<n;i++)cout<<G[i]<<' ';
    cout<<endl;
    exit(1);
}
// In a monochromatic triple contained in one neighborhood the opposite
// pivot sees the whole triple. Its three neighborhoods must be disjoint
// after dropping that pivot. With two vertices in the neighborhood,
// neither of them can have a common neighbor with the third vertex in R.
int needMono,sideMask;
M pivotMask[2];
struct Proposal {int i,j,l;};
Proposal stars[1540];
int ns;
void initMono(){
    int best=100;
    for(int t=0;t<m;t++){
        int c=g;
        for(int i=0;i<k;i++)if(t>>i&1)c+=x[i]-pc(rr[i]&~t);else c+=y[i];
        if(c<best){best=c;sideMask=t;}
    }
    needMono=(lo-best)/2+1;
    if(best>lo){needMono=0;return;}
    int rrBound=0;
    for(int i=0;i<k;i++)for(int j=0;j<i;j++){
        if(((sideMask>>i)^(sideMask>>j))&1)continue;
        if(!(rr[i]&bit(j))&&pc(G[q+i]&G[q+j])<=cap)rrBound++;
    }
    needMono-=rrBound;
    if(needMono<=0)return;
    pivotMask[0]=(bit(a)-1);pivotMask[1]=(bit(q)-1)^pivotMask[0];
    ns=0;
    for(int i=0;i<q;i++){
        int first=i<a?0:a;
        for(int j=first;j<i;j++)for(int l=first;l<j;l++){
            M x=G[i],y=G[j],z=G[l];
            if(((x&y)|(y&z)|(x&z))>>q)continue;
            stars[ns++]={i,j,l};
        }
    }
}
bool enoughMono(int i,int left){
    if(needMono<=0)return true;
    // A rows strictly before i and the two pivots are permanent.
    M immutable=(bit(i)-1)|((bit(n)-1)^(bit(q)-1));
    M fixed[2]={immutable|bit(a),immutable};
    int ub=0;
    for(int l=0;l<k;l++){
        int v=q+l,h=(sideMask&bit(l))?0:1;
        M options=pivotMask[h]&~G[v];
        int ok=0;
#ifdef SHARED_BUDGET
        int price[40];
#endif
        for(;options;options&=options-1){
            int u=countr_zero(options);
            M overlap=G[u]&G[v];
            if(overlap&fixed[h])continue;
            if(!h&&u<i&&overlap)continue;
            if(pc(overlap)>left)continue;
#ifdef SHARED_BUDGET
            price[ok]=pc(overlap);
#endif
            ok++;
        }
#ifdef SHARED_BUDGET
        // Formula (2). Each different partner of v needs separate deletions.
        sort(price,price+ok);
        int used=0,t=0;
        while(t<ok && used+price[t]<=left)used+=price[t++];
        ub+=t/2;
#else
        ub+=ok/2;
#endif
        if(ub>=needMono)return true;
    }
    if(ns+ub<needMono)return false;
    for(int j=0;j<ns;j++){
        auto [u,v,w]=stars[j];
        M X=G[u],Y=G[v],Z=G[w];
        M dup=(X&Y)|(X&Z)|(Y&Z);
        if(pc(dup&fixed[u>=a])>1)continue;
        if(v<i&&pc(Y&Z)>1)continue;
        if(u<i&&pc(dup)>1)continue;
        if(pc(dup)+pc(X&Y&Z)-2>left)continue;
        if(++ub>=needMono)return true;
    }
    return false;
}
// Delete remaining cross pairs in row order, preserving the two pivots.
void fillRows(int i,int left){
    if(left<suffix[i])return;
    if(left==0){finish();return;}
#ifndef NO_RESERVE_BOUND
    if(n<=26&&!enoughMono(i,left))return;
#endif
    if(i>=a)return;
    int maxw=left-suffix[i+1];
    if(i>1&&A[i]==A[i-1])maxw=min(maxw,pc(omit[i-1]));
    if(maxw<req[i])return;
    auto choose=[&](auto&& self,M options,M s,int w)->void{
        if(w>=req[i]){
            omit[i]=s;
            G[i]^=s<<a;
            for(M t=s;t;t&=t-1)G[a+countr_zero(t)]^=bit(i);
            fillRows(i+1,left-w);
            for(M t=s;t;t&=t-1)G[a+countr_zero(t)]^=bit(i);
            G[i]^=s<<a;
        }
        if(w==maxw)return;
        for(;options;options&=options-1){
            int j=countr_zero(options);
            if(j>1&&B[j]==B[j-1]&&!(s&bit(j-1))&&G[a+j]==G[a+j-1])continue;
            self(self,options&(options-1),s|bit(j),w+1);
        }
    };
    choose(choose,avail[i],0,0);
}
void reconstruct(int lossCount){
    fill(G,G+n,0);
    for(int i=0;i<k;i++)G[q+i]=M(rr[i])<<q;
    for(int i=0;i<q;i++){
        int s=i<a?A[i]:B[i-a];
        G[i]=M(s)<<q;
        for(int j=0;j<k;j++)if(s>>j&1)G[q+j]|=bit(i);
    }
    for(int i=0;i<a;i++){
        avail[i]=0;
        for(int j=0;j<b;j++)if(!(A[i]&B[j])){
            G[i]|=bit(a+j);G[a+j]|=bit(i);
            if(j)avail[i]|=bit(j);
        }
    }
    suffix[a]=0;
    for(int i=a-1;i>=1;i--){
        int hi=b;
        for(int j=0;j<k;j++)if(A[i]>>j&1)hi=min(hi,q-pc(G[q+j]));
        req[i]=max(0,pc(G[i])-hi);
        suffix[i]=suffix[i+1]+req[i];
    }
#ifndef NO_RESERVE_BOUND
    if(n<=26)initMono();
#endif
    fillRows(1,lossCount);
}
// Check the two lower bounds on missing pairs separately.
void test(int D){
    ++cand;
    int d[5];
    for(int i=0;i<k;i++){
        d[i]=x[i]+y[i]+pc(rr[i]);
        for(int j=0;j<i;j++)if((rr[i]>>j&1)&&d[i]+d[j]>q)return;
    }
    int u=0,v=0,missing=0;
    for(int i=0;i<a;i++){
        int ban=0,hi=b;
        for(int j=0;j<b;j++)ban+=bool(A[i]&B[j]);
        for(int j=0;j<k;j++)if(A[i]>>j&1)hi=min(hi,q-d[j]);
        u+=max(ban,b+pc(A[i])-hi);
        missing+=ban;
    }
    if(u>D)return;
    for(int i=0;i<b;i++){
        int hi=a;
        for(int j=0;j<k;j++)if(B[i]>>j&1)hi=min(hi,q-d[j]);
        v+=max(na[B[i]],a+pc(B[i])-hi);
    }
    if(v>D)return;
    int c=cheap();
    if(c<costmin)return;

    reconstruct(D-missing);++valid;
}
// Each column uses at least loss[mask] of the remaining budget.
int boundY[5],allowed[32],countB;
void sideB(int j,int pos,int budget){
    if(j==b){
        if(tB>tA)return;
        test(a*b+g+tA+tB-f);return;
    }
    for(int u=pos;u<countB;u++){
        int s=allowed[u],w=pc(s);
        bool skip=false;
        if(k==5)for(int t=s;t;t&=t-1)if(y[countr_zero(unsigned(t))]>=boundY[countr_zero(unsigned(t))]){skip=true;break;}
        if(skip)continue;
        if(loss[s]>budget)continue;
        if(tB+(b-j)*k<max(costmin-g,f-a*b-g))return;
        B[j]=s;tB+=w;
        for(int i=0;i<k;i++)y[i]+=s>>i&1;
        sideB(j+1,u,budget-loss[s]);
        for(int i=0;i<k;i++)y[i]-=s>>i&1;
        tB-=w;
    }
}
int twins[5];
void sideA(int i,int pos,int unsep){
    if(tA+(a-i)*k<max(costmin-g,f-a*b-g))return;
    if(i==a){
        // Arbitrary ordering by multiplicity for k<5, first difference for k=5.
        if(k<5){
            for(int j=0;j<k;j++)for(int l=0;l<j;l++)
                if((rr[j]&~(1<<l))==(rr[l]&~(1<<j))&&x[j]>x[l])return;
        }
        int budget=a*b+g+tA-f;
        int total=0,cost=g;
        // Missing pairs incident to neighbors of this remainder vertex.
        if(k==5)for(int j=0;j<k;j++){
            int t=x[j],r=pc(rr[j]);
            int u=b-1;
            if(t)u=min(u,a-r-t+budget/t);
            while(u>0&&u*(t+r+u-b)>budget)u--;
            if(u<0||t*(t+r+u-a)>budget)return;
            boundY[j]=u;
            total+=u;
            cost+=min(u,t);
        }
        if(k==5&&(total<f-a*b-g||cost<costmin))return;
        countB=0;
        int best=0;
        ++tries;
        for(int u=0;u<nn;u++){
            int s=types[u];na[s]=0;
            for(int j=0;j<a;j++)na[s]+=bool(A[j]&s);
            loss[s]=max(0,na[s]-pc(s));
            if(k<5||loss[s]<=budget){
                allowed[countB++]=s;
                best=max(best,pc(s)-loss[s]);
            }
        }
        if(k<5||(b-1)*best+budget>=f-a*b-g)sideB(1,0,budget);
        return;
    }
    for(int j=pos;j<nn;j++){
        int s=types[j];
        int next=unsep;
        bool skip=false;
        for(int h=unsep;h;h&=h-1){
            int j=countr_zero(unsigned(h));
            if(twins[j]&s){
                if(s>>j&1)continue;
                next^=1<<j;
            }else if(s>>j&1){skip=true;break;}
        }
        if(skip)continue;
        A[i]=s;tA+=pc(s);
        for(int l=0;l<k;l++)x[l]+=s>>l&1;
        sideA(i+1,j,next);
        for(int l=0;l<k;l++)x[l]-=s>>l&1;
        tA-=pc(s);
    }
}
int main(int argc,char**argv){
 if(argc!=4 && argc!=5)return 2;
 n=atoi(argv[1]);f=atoi(argv[2]);int r0=atoi(argv[3]);
 if(n<23||n>39||r0!=15)return 2;
 int first=n*(n-1)/4+1-2*r0;
 if(f<first||f>=(n-1)*(n-1)/4-5)return 2;
 int p=(f-first)/2;
 L=r0-p;cap=2+2*p;lo=r0;
 costmin=n>=28?10:8;
 int limit=min(n<=26?5:4,n-(4*f+n-1)/n);
 for(k=1;k<=limit;k++){
    if(argc==5&&k!=atoi(argv[4]))continue;
    // Excluded by the centered incidence inequality in check_fifteen.py.
    if(k==5&&((n==24&&f==114)||(n==25&&f>=124)||(n==26&&f%2==0)))continue;
    q=n-k;m=1<<k;
    for(int z=0;z<1<<(k*(k-1)/2);z++){
        fill(rr,rr+5,0);g=pc(z);int l=0;
        for(int i=0;i<k;i++)for(int j=0;j<i;j++)if(z>>l++&1)rr[i]|=1<<j,rr[j]|=1<<i;
        bool ok=true;
        for(int i=0;i<k;i++){
            if(i&&pc(rr[i])>pc(rr[i-1]))ok=false;
            for(int j=0;j<i;j++)if((rr[i]>>j&1)&&(rr[i]&rr[j]))ok=false;
        }
        if(!ok)continue;
        nn=0;
        for(int s=0;s<m;s++){
            bool good=true;
            for(int i=0;i<k;i++)if((s>>i&1)&&(s&rr[i]))good=false;
            if(good)types[nn++]=s;
        }
        for(a=1;a<=q-1;a++){
            b=q-a;if(a*b+g+min(a-1,b-1)*k<f)continue;
            if(k==5&&(1+max(a,b))*(a-b)*(a-b)>q*(n*q-4*f))continue;
            int first=0;
            for(int i=0;i<k;i++)for(int j=i-1;j>=0;j--)
                if((rr[i]&~(1<<j))==(rr[j]&~(1<<i))){
                    twins[i]=1<<j;first|=1<<i;break;
                }
            sideA(1,0,k==5?first:0);
        }
    }
    cout<<"PASS "<<r0<<" "<<n<<" "<<f<<" "<<k<<" "<<tries<<" "<<cand<<" "<<valid<<" "<<leaves<<" "<<filtered<<" "<<packing<<endl;
    tries=cand=valid=leaves=filtered=packing=0;
 }
}
