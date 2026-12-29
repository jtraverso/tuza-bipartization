// Enumerate triangle-free enlarged leaves by a maximum degree-sum edge.
// See FIVE-REMAINDER.md for the proof of the bounds on k and the cut cost.

extern "C" int printf(const char*,...);
extern "C" int atoi(const char*);
extern "C" void exit(int);
extern "C" void* memset(void*,int,__SIZE_TYPE__);
int min(int a,int b){return a<b?a:b;}
int max(int a,int b){return a>b?a:b;}
template<class T> void fill(T* s,T* end,int v){while(s!=end)*s++=v;}
#define countr_zero __builtin_ctz
#define popcount __builtin_popcount
template<class T>struct vector{
 T data[1400]; int count=0;
 int size()const{return count;}
 void push_back(T x){if(count==1400)exit(5);data[count++]=x;}
 T operator[](int i)const{return data[i];}
 T* begin(){return data;}
 T* end(){return data+count;}
};
int pc(int x){return popcount((unsigned)x);}
int n,a,b,k,m,rr[5],g,q,f,costmin;
int A[32],B[32],types[32],x[5],y[5],na[32],loss[32],tA,tB,nn;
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

using M=unsigned;
M bit(int i){return 1u<<i;}
int cap,L,lo;
long long leaves=0,filtered=0,packing=0;
M G[32],omit[32],avail[32];
int req[32],suffix[33];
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
bool fitsCut(M side, const vector<M>& T){
    int c=0;
    for(int i=0;i<n;i++){
        M own=(side&bit(i))?side:~side;
        c+=pc(G[i]&own&(bit(i)-1));
        if(c>lo)return true;
    }
    vector<M> mono;
    for(int i=0;i<T.size();i++){ M tri=T[i]; if(!(tri&side)||!(tri&~side))mono.push_back(tri); }
    return packs(mono,(lo-c)/2+1);
}



bool fewInternal(const M* graph,const int* order,int at,M A,M B,int cost){
    if(cost>7)return false;
    if(at==n)return true;
    int reserve=cost;
    for(int i=at;i<n;i++){
        M neighbors=graph[order[i]];
        reserve+=min(pc(neighbors&A),pc(neighbors&B));
        if(reserve>7)return false;
    }
    int v=order[at];
    int toA=pc(graph[v]&A), toB=pc(graph[v]&B);
    if(toA<=toB){
        if(fewInternal(graph,order,at+1,A|bit(v),B,cost+toA))return true;
        return fewInternal(graph,order,at+1,A,B|bit(v),cost+toB);
    }
    if(fewInternal(graph,order,at+1,A,B|bit(v),cost+toB))return true;
    return fewInternal(graph,order,at+1,A|bit(v),B,cost+toA);
}
bool survivesTransfer(int apex,int end){
    M graph[32];
    int degree[32],order[32];
    for(int i=0;i<n;i++){
        graph[i]=G[i];
        order[i]=i;
    }
    graph[apex]^=bit(end);
    graph[end]^=bit(apex);
    for(int i=0;i<n;i++)degree[i]=pc(graph[i]);
    bool largeSum=false;
    for(int i=0;i<n&&!largeSum;i++)for(M edges=graph[i]&(bit(i)-1);edges;edges&=edges-1)
        if(degree[i]+degree[countr_zero(edges)]>=14){largeSum=true;break;}
    if(!largeSum)return true;
    for(int j=1;j<n;j++){
        int p=j;
        while(p&&degree[order[p]]>degree[order[p-1]]){
            int tmp=order[p];order[p]=order[p-1];order[--p]=tmp;
        }
    }
    return fewInternal(graph,order,1,bit(order[0]),0,0);
}

bool validateOpening(int apex,int x,int y,const vector<M>& T){
    const M originalWitnesses=(G[x]&G[y])^bit(apex);
    const M exceptionalBase=pc(originalWitnesses)==2?originalWitnesses:0;
    for(M w=originalWitnesses;w;w&=w-1)
        if(pc(G[countr_zero(w)])>pc(G[apex]))return false;
    if(f==61&&(!survivesTransfer(apex,x)||!survivesTransfer(apex,y)))return false;
    M H[32];
    int degree[32];
    for(int i=0;i<n;i++)H[i]=G[i];
    H[apex]^=bit(x)|bit(y);
    H[x]^=bit(apex);
    H[y]^=bit(apex);
    for(int i=0;i<n;i++)degree[i]=pc(H[i]);
    const M base=bit(x)|bit(y);
    vector<M> possible,necessary;
    for(int i=0;i<T.size();i++){
        M triangle=T[i];
        if((triangle&base)==base)continue;
        bool ok=true,threeWitnesses=false;
        for(M bits=triangle;bits&&ok;bits&=bits-1){
            int vertex=countr_zero(bits);
            M pair=triangle^bit(vertex);
            int p=countr_zero(pair);
            int q0=countr_zero(pair&(pair-1));
            M found=H[p]&H[q0];
            if(pc(G[p]&G[q0])==3){
                threeWitnesses=true;
                if((pair&bit(apex))==0||(G[vertex]&base))ok=false;
            }
            if(pc(found)>1&&(pair!=exceptionalBase||vertex==apex))ok=false;
            for(;found&&ok;found&=found-1)
                if(degree[countr_zero(found)]>degree[vertex]+2)ok=false;
        }
        if(ok){
            possible.push_back(triangle);
            if(threeWitnesses)necessary.push_back(triangle);
        }
    }
    if(possible.size()<L||!necessary.size())return false;
    for(int t=0;t<m;t++){
        M side=(bit(a)-1)|(M(t)<<q);
        if(!fitsCut(side,possible))return false;
    }
    for(M triangle:necessary){
        vector<M> next;
        for(M other:possible)if(pc(triangle&other)<2)next.push_back(other);
        if(packs(next,L-1))return true;
    }
    return false;
}
bool hasHighCost(const int* degree){
    for(int t=0;t<m;t++){
        int c=g;
        for(int i=0;i<k;i++)c+=(t>>i&1)?x[i]-pc(rr[i]&~t):y[i];
        if(c<8)return false;
        M side=(bit(a)-1)|(M(t)<<q);
        for(int i=0;i<n;i++){
            M same=G[i]&(side&bit(i)?side:~side);
            if(c+degree[i]-2*pc(same)<8)return false;
        }
    }
    return true;
}

void finish(){
    ++leaves;
    int deg[32];
    for(int i=0;i<n;i++)deg[i]=pc(G[i]);
    for(int i=0;i<n;i++)for(M t=G[i]&(bit(i)-1);t;t&=t-1)if(deg[i]+deg[countr_zero(t)]>q)return;
    ++filtered;
    if(!hasHighCost(deg))return;
    M thin[32]={},zero[32]={};
    bool threeWitnessPair=false;
    for(int i=0;i<n;i++)for(M t=(bit(i)-1)&~G[i];t;t&=t-1){
        int j=countr_zero(t),c=pc(G[i]&G[j]);
        if(c<=cap)thin[i]|=bit(j);
        if(c==0)zero[i]|=bit(j);
        if(c==3)threeWitnessPair=true;
    }
    if(!threeWitnessPair)return;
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
    for(int t=0;t<m;t++){
        M side=(bit(a)-1)|(M(t)<<q);
        if(!fitsCut(side,T))return;
        for(int i=0;i<q;i++)if(!fitsCut(side^bit(i),T))return;
    }
    bool tried[19][19][19]={};
    for(M triangle:T)for(M bits=triangle;bits;bits&=bits-1){
        int third=countr_zero(bits);
        M pair=triangle^bit(third);
        int p=countr_zero(pair),r=countr_zero(pair&(pair-1));
        M common=G[p]&G[r];
        if(pc(common)!=3)continue;
        for(M apexBits=pair;apexBits;apexBits&=apexBits-1){
            int apex=countr_zero(apexBits);
            for(M samples=common&~G[third];samples;samples&=samples-1){
                int x=countr_zero(samples);
                for(M bitsY=samples&(samples-1);bitsY;bitsY&=bitsY-1){
                    int y=countr_zero(bitsY);
                    if(tried[apex][x][y]||pc(G[x]&G[y])<3)continue;
                    tried[apex][x][y]=true;
                    if(!validateOpening(apex,x,y,T))continue;
                    printf("OPEN %d %d %d %d %d opening %d %d %d\n",n,f,a,b,k,apex,x,y);
                    for(int i=0;i<n;i++)printf("%u ",G[i]);
                    printf("\n");
                    exit(1);
                }
            }
        }
    }
}
// Delete remaining cross pairs in row order, preserving the two pivots.
void fillRows(int i,int left){
    if(left<suffix[i])return;
    if(left==0){finish();return;}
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
void sideB(int j,int pos,int budget){
    if(j==b){
        if(tB>tA)return;
        test(a*b+g+tA+tB-f);return;
    }
    for(int u=pos;u<nn;u++){
        int s=types[u],w=pc(s);
        if(loss[s]>budget)continue;
        if(tB+(b-j)*k<max(costmin-g,f-a*b-g))return;
        B[j]=s;tB+=w;
        for(int i=0;i<k;i++)y[i]+=s>>i&1;
        sideB(j+1,u,budget-loss[s]);
        for(int i=0;i<k;i++)y[i]-=s>>i&1;
        tB-=w;
    }
}
void sideA(int i,int pos){
    if(tA+(a-i)*k<max(costmin-g,f-a*b-g))return;
    if(i==a){
        for(int j=0;j<k;j++)for(int l=0;l<j;l++)
            if((rr[j]&~(1<<l))==(rr[l]&~(1<<j))&&x[j]>x[l])return;
        ++tries;
        for(int u=0;u<nn;u++){
            int s=types[u];na[s]=0;
            for(int j=0;j<a;j++)na[s]+=bool(A[j]&s);
            loss[s]=max(0,na[s]-pc(s));
        }
        sideB(1,0,a*b+g+tA-f);return;
    }
    for(int j=pos;j<nn;j++){
        int s=types[j];
        A[i]=s;tA+=pc(s);
        for(int l=0;l<k;l++)x[l]+=s>>l&1;
        sideA(i+1,j);
        for(int l=0;l<k;l++)x[l]-=s>>l&1;
        tA-=pc(s);
    }
}
int main(int argc,char**argv){
 if(argc!=4 && argc!=5)return 2;
 n=atoi(argv[1]);f=atoi(argv[2]);int r0=atoi(argv[3]);
 if(n!=19||r0!=14)return 2;
 int first=n*(n-1)/4+1-2*r0;
 if(f<first||f>=(n-1)*(n-1)/4-5)return 2;
 int p=(f-first)/2;
 L=r0-p;cap=3;lo=r0;
 costmin=8;
 if(f!=60&&f!=61)return 2;
 int limit=min(5,n-(4*f+n-1)/n);
 for(k=1;k<=limit;k++){
    if(argc==5&&k!=atoi(argv[4]))continue;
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
            sideA(1,0);
        }
    }
    printf("PASS %d %d %d %d %lld %lld %lld %lld %lld %lld\n",r0,n,f,k,tries,cand,valid,leaves,filtered,packing);
    tries=cand=valid=leaves=filtered=packing=0;
 }
}
