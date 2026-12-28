// Four monochromatic light triples at order 19. Indices 16 to 24. See TWO-LAYERS-19.md.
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
 void clear(){count=0;}
 T data[1400]; int count=0;
 int size()const{return count;}
 void push_back(T x){if(count==1400)exit(5);data[count++]=x;}
 T operator[](int i)const{return data[i];}
 T* begin(){return data;}
 T* end(){return data+count;}
};

extern "C" int scanf(const char*,...);
#define countl_zero __builtin_clz
#define abort() exit(4)
template<class T,int n> struct array{T d[n];T operator[](int i)const{return d[i];}};
struct Pair{int x,y;};
int read(){int x;if(scanf("%d",&x)!=1)exit(3);return x;}
using M=unsigned;
M bit(int i){return 1u<<i;}
int pc(M s){return popcount(s);}
int n,a,b,xmin,na,nb,va,vb,idx;
M R[24],C[24],Ar[24],Br[24],A[5],B[5];
vector<array<int,5>> dual[24];
long long nodes,matrices,rich,ok;
struct State {M pair[2]={};int count[2]={};};
bool check(M x,M y,M z){
    M p=x&y,q=x&z,r=y&z;
    return pc(p)<=2&&pc(q)<=2&&pc(r)<=2&&
    ((!!p+!!q+!!r<2)||pc(p|q|r)==1);
}
bool selected(int i,int j){return i<a?(Ar[i]&Ar[j]):(Br[i-a]&Br[j-a]);}
long long complete,tests;
M g2[24],chosen[5];
vector<Pair> inside;
bool admissible(M t,bool light){
    M u=t;
    int hits=0;
    M seen=0;
    for(;u;u&=u-1){
        int x=countr_zero(u);
        M base=t^bit(x);
        if(!base)abort();
        M w=g2[countr_zero(base)]&g2[31-countl_zero(base)];
        if(!w)continue;
        if(light&&pc(w)>2)return false;
        ++hits;seen|=w;
        for(;w;w&=w-1)if(pc(g2[countr_zero(w)])>pc(g2[x])+2)return false;
    }
    return hits<2||pc(seen)==1;
}
bool extendPacking(const vector<M>& more,int cnt){
    if(cnt<=0)return true;
    for(int i=0;i+cnt<=int(more.size());i++){
        vector<M> next;
        for(int j=i+1;j<int(more.size());j++)if(pc(more[i]&more[j])<2)next.push_back(more[j]);
        if(extendPacking(next,cnt-1))return true;
    }
    return false;
}
void inspect(){
    {
    // In a minimum F cut every internal H neighbor forbids its opposite contacts.
    for(int i=0;i<n;i++){
        M side=i<a?bit(a)-1:((bit(n)-1)^(bit(a)-1));
        M opp=(bit(n)-1)^side, same=g2[i]&side;
        M avail=opp;
        for(M t=same;t;t&=t-1)avail&=~g2[countr_zero(t)];
        if(pc(same)>pc(avail))return;
    }
    }
    ++complete;
    for(int i=0;i<na+nb;i++)if(!admissible(chosen[i],true))return;
    ++tests;
    M ban[24]={};
    for(int i=0;i<na+nb;i++)for(M v=chosen[i];v;v&=v-1)ban[countr_zero(v)]|=chosen[i];
    vector<M> more;
    for(int i=0;i<n;i++)for(int j=0;j<i;j++){
        if((g2[i]|ban[i])&bit(j))continue;
        M cand=(bit(j)-1)&~(g2[i]|g2[j]|ban[i]|ban[j]);
        for(;cand;cand&=cand-1){
            M t=bit(i)|bit(j)|bit(countr_zero(cand));
            if(admissible(t,false))more.push_back(t);
        }
    }
    if(!extendPacking(more,13-na-nb))return;
    printf("OPEN %d %d %d\n",a,b,idx);
    for(int i=0;i<n;i++)printf("%u ",g2[i]);
    printf("\n");
    exit(1);
}
int required[24];
void add(int start,int need,int room,int sum){
    if(sum>2*room)return;
    if(need<=0&&sum==0)inspect();
    if(!room)return;
    for(int k=start;k+max(1,need)<=int(inside.size());k++){
        auto [i,j]=inside[k];
        if(g2[i]&g2[j])continue;
        g2[i]|=bit(j);g2[j]|=bit(i);
        int paid=(required[i]>0)+(required[j]>0);
        --required[i];--required[j];
        add(k+1,need-1,room-1,sum-paid);
        ++required[i];++required[j];
        g2[i]^=bit(j);g2[j]^=bit(i);
    }
}
void visit(int X){
    ++matrices;
    M g[24]={},possible[24]={};
    for(int i=0;i<a;i++)g[i]=R[i]<<a;
    for(int i=0;i<b;i++)g[a+i]=C[i];
    int places=0;
    for(int i=0;i<n;i++)for(int j=0;j<i;j++)
        if((j<a)==(i<a)&&!selected(i,j)&&!(g[i]&g[j])){
            possible[i]|=bit(j);possible[j]|=bit(i);places++;
        }
    int cap=min(7,n*(n-1)/4-24-X); // only new two values of h
    int need=n*(n-1)/4-25-X;
    if(cap<0||places<need)return;
    ++rich;
    int used=0;
    for(int i=0;i<n;i++){
        int req=0;
        for(int j=0;j<(i<a?na:nb);j++){
            M t=i<a?A[j]:(B[j]<<a);
            if(!(t&bit(i)))continue;
            t^=bit(i);
            if(!t)abort();
            M w=g[countr_zero(t)]&g[31-countl_zero(t)];
            for(;w;w&=w-1)req=max(req,pc(g[countr_zero(w)])-pc(g[i])-2);
        }
        if(req>pc(possible[i]))return;
        used+=req;required[i]=req;
    }
    if(used>2*cap)return;
    ++ok;
    inside.clear();
    for(int i=0;i<n;i++)for(M t=possible[i]&(bit(i)-1);t;t&=t-1)inside.push_back({i,countr_zero(t)});
    for(int i=0;i<n;i++)g2[i]=g[i];
    add(0,need,cap,used);
}
int maxA(int i,int j){
    M t=A[j]&(bit(i)-1);
    if(!t)return b+2;
    M x=R[countr_zero(t)];
    if(pc(t)==1)return b+2-pc(x);
    M y=R[31-countl_zero(t)];
    if(x&y)return b-pc(x|y)+(pc(x&y)==1);
    return min(b,b-pc(x|y)+min(2,max(pc(x),pc(y))));
}
int available[12][1024];
void rec(int i,int X,State state){
    nodes++;
    if(idx==19&&i>1&&i<=3&&pc(R[i-1])>pc(R[i-2]))return;
    if(idx==24){
        if(i==4&&pc(R[3])>pc(R[1]))return;
        if(i&&pc(R[0])>3)return;
        if(pc(C[0])>3)return;
        if(i>=1){
            for(int h=0;h<i;h++){
                unsigned u=((R[h]>>1)&3),v=((R[h]>>3)&3);
                if(u!=v){
                    if(u<v)return;
                    break;
                }
            }
        }
        if(2*a+4-pc(C[0])+a*(b-5)<53)return;
        if(i>=5){
            int maxout=X+(a-i)*(b-3)+4-state.count[0]-state.count[1];
            if(maxout<53)return;
        }
    }
    if(i==a){if(X>=xmin)visit(X);return;}
    int left=a-i,limit=X+b*left-xmin;
    if(limit<0)return;
    int extraA=0;
    if(i<va){
        int bound=2*na;
        for(int j=0;j<b;j++){
            bound+=available[i][C[j]];
            for(int l=0;l<na;l++)bound-=max(0,pc(C[j]&A[l])-1);
        }
        extraA=max(0,(va-i)*b-bound);
    }
    int outside=max(0,(a-max(i,va))*(vb-nb)-2*nb);
    if(extraA+outside>limit)return;
    int spill=0;
    for(int j=0;j<nb;j++)spill+=pc(state.pair[j])==3?2:state.count[j];
    if(idx==24 && i>=va && X+left*(b-3)+4-spill<xmin)return;

    int deficit[5]={};
    for(int j=0;j<na;j++){
        int m=pc(A[j]>>i);
        if(m)deficit[j]=max(0,m*b-maxA(i,j));
    }
    for(auto z:dual[i]){
        int s=0;
        for(int j=0;j<na;j++)s+=z[j]*deficit[j];
        if(s>2*(limit-outside))return;
    }
    int lost=0;
    for(int j=0;j<nb;j++){
        int q=2*left-2+state.count[j];
        if(pc(state.pair[j])==3)q=2*left;
        lost+=max(0,q);
        if(q>limit)return;
    }
    if(nb==2&&(B[0]&B[1]))lost-=left;
    if(lost>limit)return;
    if(i>=va && left>limit){
        // No column edge fits. Two future rows cannot be adjacent if the budget is below b.
        if(limit<b){
            int places=0;
            for(int x=0;x<i;x++)if(pc(R[x])<b){
                for(int y=0;y<x;y++)if(!(Ar[x]&Ar[y])&&!(R[x]&R[y])&&pc(R[y])<b)places++;
                places+=pc(R[x])?min(left,limit/pc(R[x])):left;
            }
            if(places<60-X-left*b)return;
        }
    }
    if(i>=3){
        int bound[24];
        fill(bound,bound+b,a);
        for(int j=0;j<na;j++)if(!(A[j]>>i)){
            for(M z=A[j];z;z&=z-1){
                int x=countr_zero(z);
                M pair=A[j]^bit(x);
                if(!pair)abort();
                M wit=R[countr_zero(pair)]&R[31-countl_zero(pair)];
                if(!wit)continue;
                int possible=0;
                for(int y=0;y<i;y++)if(x!=y&&!(Ar[x]&Ar[y])&&!(R[x]&R[y])&&pc(R[x])<b&&pc(R[y])<b)possible++;
                if(pc(R[x])<b)possible+=pc(R[x])?min(left,limit/pc(R[x])):left;
                int hi=pc(R[x])+2+min(7,min(possible,a-1-2*pc(Ar[x])));
                for(;wit;wit&=wit-1){
                    int y=countr_zero(wit);
                    bound[y]=min(bound[y],hi);
                }
            }
        }
        int must=0;
        for(int j=0;j<b;j++){
            int h=bound[j]-pc(C[j]);
            if(h<0)return;
            must+=max(0,left-h);
        }
        if(must>limit)return;
    }
    M first[24]={};
    for(int j=1;j<b;j++)for(int l=0;l<j;l++)
        if(C[l]==C[j]&&Br[l]==Br[j])first[j]|=bit(l);
    int maxdeg=b;
    if(i&&Ar[i]==Ar[i-1])maxdeg=pc(R[i-1]);
    for(int j=0;j<na;j++)if((Ar[i]&bit(j))&&pc(A[j]>>i)==1)
        maxdeg=min(maxdeg,maxA(i,j));
    int free=limit-max(0,3*left-4+spill);
    auto generate=[&](auto&& self,int pos,M row,int deg)->void{
        if(idx==24 && i>=va && pos>=5 && pos-5-pc(row>>5)>free)return;
        if(deg>maxdeg||deg+(b-pos)<b-limit)return;
        if(pos<b){
            self(self,pos+1,row,deg);
            if(!(first[pos]&~row))self(self,pos+1,row|bit(pos),deg+1);
            return;
        }
        for(int j=0;j<na;j++)if(Ar[i]&bit(j)){
            M t=A[j]&(bit(i)-1);
            if(!t)continue;
            M x=R[countr_zero(t)];
            if(pc(t)==1){if(pc(row&x)>2)return;}
            else if(!check(x,R[31-countl_zero(t)],row))return;
        }
        State next=state;
        for(int j=0;j<nb;j++){
            M s=B[j]&row;
            if(pc(s)<2)continue;
            if(state.count[j]&&(s!=state.pair[j]||pc(s)==3))return;
            next.pair[j]=s;
            if(++next.count[j]>2)return;
        }
        R[i]=row;
        for(M t=row;t;t&=t-1)C[countr_zero(t)]|=bit(i);
        rec(i+1,X+deg,next);
        for(M t=row;t;t&=t-1)C[countr_zero(t)]^=bit(i);
    };
    generate(generate,0,0,0);
}
void setup(){
    fill(A,A+5,0);fill(B,B+5,0);
    for(int i=0;i<va;i++)for(int j=0;j<na;j++)if(Ar[i]&bit(j))A[j]|=bit(i);
    for(int i=0;i<vb;i++)for(int j=0;j<nb;j++)if(Br[i]&bit(j))B[j]|=bit(i);
    for(int j=0;j<na;j++)chosen[j]=A[j];
    for(int j=0;j<nb;j++)chosen[na+j]=B[j]<<a;
    for(int i=0;i<va;i++){
        for(M x=0;x<bit(i);x++){
            int best=0;
            for(M y=0;y<bit(va-i);y++){
                bool allow=true;
                for(int j=0;j<na;j++)if(pc((x|(y<<i))&A[j])>max(1,pc(x&A[j])))allow=false;
                if(allow)best=max(best,pc(y));
            }
            available[i][x]=best;
        }
    }
    for(int i=0;i<a;i++){
        dual[i].clear();
        for(int z=1;z<243;z++){
            array<int,5> m={z%3,z/3%3,z/9%3,z/27%3,z/81};bool good=true;
            for(int j=0;j<5;j++)if(m[j]&&!(A[j]>>i))good=false;
            for(int l=i;l<va;l++){
                int s=0;
                for(int j=0;j<na;j++)if(Ar[l]&bit(j))s+=m[j];
                if(s>2)good=false;
            }
            if(good)dual[i].push_back(m);
        }
    }
}
int main(int argc,char** argv){
    n=19;xmin=53;
    for(idx=0;idx<25;idx++){
        fill(Ar,Ar+24,0);fill(Br,Br+24,0);
        na=read();va=read();
        for(int i=0;i<va;i++)Ar[i]=read();
        nb=read();vb=read();
        for(int i=0;i<vb;i++)Br[i]=read();
        if(argc>1&&idx!=atoi(argv[1]))continue;
        if(idx<16)continue;
        complete=tests=nodes=matrices=rich=ok=0;
        for(a=va;a<=n-vb;a++){
            if(idx==24&&(a<8||a>9))continue;
            if(idx==24)complete=tests=nodes=matrices=rich=ok=0;
            b=n-a;
            if(a*b<xmin)continue;
            setup();rec(0,0,{});
            if(idx==24)printf("ROW 19 %d %lld %lld %lld %lld %lld %lld\n",idx,nodes,matrices,rich,ok,complete,tests);
        }
        if(idx!=24)printf("ROW 19 %d %lld %lld %lld %lld %lld %lld\n",idx,nodes,matrices,rich,ok,complete,tests);
    }
}
