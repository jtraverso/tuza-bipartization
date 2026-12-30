// Two unlabelled vertices at a maximally labelled pentagon.
// See ORDER19-PENTAGON-CONTACTS.md for the hypotheses and coverage proof.
extern "C" int printf(const char*,...);
extern "C" int atoi(const char*);
extern "C" void exit(int);
extern "C" int fflush(void*);
using Mask=unsigned;
const int n=17;
Mask bit(int v){return 1u<<v;}
int pc(Mask x){return __builtin_popcount(x);}
int first(Mask x){return __builtin_ctz(x);}
int a[5],label[n],goal,leaveTarget,cutFloor,caps[5],m;
Mask core,H[n],L[n];
int last;
long long checked,eligible_difficult,open;
int shapes, borderEdges, partialEdge;
long long fullContacts,openContacts;
Mask classMask[5],intact;
int classHoles[n];
Mask openingForbidden;

bool matching(Mask vertices,int need){
    if(!need)return true;
    if(pc(vertices)<2*need)return false;
    int x=-1,best=n+1;
    for(Mask active=vertices;active;active&=active-1){
        const int v=first(active), degree=pc(L[v]&vertices);
        if(degree<best){x=v;best=degree;}
    }
    Mask rest=vertices^bit(x);
    for(Mask next=L[x]&rest;next;next&=next-1)
        if(matching(rest^(next&-next),need-1))return true;
    return matching(rest,need);
}

struct Triangle{int a,b,c;};
Triangle triangles[1000];
int triangle_count;
void toggle(Triangle t){
    L[t.a]^=bit(t.b)|bit(t.c);
    L[t.b]^=bit(t.a)|bit(t.c);
    L[t.c]^=bit(t.a)|bit(t.b);
}

bool simultaneous(Mask firstVertices, Mask secondVertices, int p, int q){
    if(!p)return matching(secondVertices,q);
    if(pc(firstVertices)<2*p)return false;
    int v=-1,smallest=n+1;
    for(Mask active=firstVertices;active;active&=active-1){
        const int x=first(active), degree=pc(L[x]&firstVertices);
        if(degree<smallest){v=x;smallest=degree;}
    }
    Mask rest=firstVertices^bit(v);
    for(Mask next=L[v]&rest;next;next&=next-1){
        const int w=first(next);
        L[v]^=bit(w); L[w]^=bit(v);
        const bool ok=simultaneous(rest^bit(w),secondVertices,p-1,q);
        L[v]^=bit(w); L[w]^=bit(v);
        if(ok)return true;
    }
    return simultaneous(rest,secondVertices,p,q);
}

bool mixSize(Mask vertices,int mix){
    if(!matching(vertices,(mix+1)/2))return false;
    for(int p=(mix+1)/2;2*p<=pc(vertices);p++)
        if(simultaneous(vertices,vertices,p,mix-p))return true;
    return false;
}

bool full(int start,int q,int edges){
    const Mask all=bit(n)-1;
    if(edges>=14-q&&mixSize(all,14-q))return true;
    if(goal==13&&edges>=13-q&&matching(all,(14-q)/2)){
        for(int z=0;z<n;z++)if(mixSize(all^bit(z),13-q))return true;
    }
    if(q>=m/2||edges<3)return false;
    for(int i=start;i<triangle_count;i++){
        Triangle t=triangles[i];
        if(!(L[t.a]&bit(t.b))||!(L[t.a]&bit(t.c))||!(L[t.b]&bit(t.c)))continue;
        toggle(t);
        bool ok=full(i+1,q+1,edges-3);
        toggle(t);
        if(ok)return true;
    }
    return false;
}

Mask cutSide[5];
int cutCost[5];
Mask graph[19], link[2][n];
int degree[19];

bool admissible(int x,int y,int z){
    const int v[3]={x,y,z};
    Mask witnesses=0;
    for(int i=0;i<3;i++){
        const int a=v[(i+1)%3], b=v[(i+2)%3];
        if(graph[a]&bit(b))return false;
        const Mask w=graph[a]&graph[b];
        if(pc(w)>1||(w&&degree[first(w)]>degree[v[i]]+2))return false;
        witnesses|=w;
    }
    return pc(witnesses)<=1;
}

bool pairMatching(Mask avail,Mask rest,int p,int q){
    if(!p){
        Mask save[n];
        for(int i=0;i<n;i++){save[i]=L[i];L[i]=link[1][i];}
        const bool ok=matching(rest,q);
        for(int i=0;i<n;i++)L[i]=save[i];
        return ok;
    }
    if(pc(avail)<2*p)return false;
    int x=-1,lowest=n+1;
    for(Mask active=avail;active;active&=active-1){
        const int u=first(active),d=pc(link[0][u]&avail);
        if(d<lowest){lowest=d;x=u;}
    }
    avail^=bit(x);
    for(Mask active=link[0][x]&avail;active;active&=active-1){
        const int y=first(active);
        const bool both=link[1][x]&bit(y);
        if(both){link[1][x]^=bit(y);link[1][y]^=bit(x);}
        const bool ok=pairMatching(avail^bit(y),rest,p-1,q);
        if(both){link[1][x]^=bit(y);link[1][y]^=bit(x);}
        if(ok)return true;
    }
    return pairMatching(avail,rest,p,q);
}

bool possibleMix(Mask live,int need){
    Mask a=0,b=0;
    for(Mask active=live;active;active&=active-1){
        const int i=first(active);
        if(link[0][i]&live)a|=bit(i);
        if(link[1][i]&live)b|=bit(i);
    }
    if(pc(a)/2+pc(b)/2<need)return false;
    for(int p=need-pc(b)/2;p<=pc(a)/2;p++)
        if(pairMatching(a,b,p,need-p))return true;
    return false;
}

Triangle actualTriangles[1000];
int actualCount;
Mask pairAnchors;
bool packWithContacts(int start,int q,int safe=0){
    for(Mask anchors=pairAnchors;anchors;anchors&=anchors-1)
        if(possibleMix((bit(n)-1)^(anchors&-anchors),13-q))return true;
    if(possibleMix(bit(n)-1,14-q))return true;
    for(int i=start;i<actualCount;i++){
        Triangle t=actualTriangles[i];
        if(!(L[t.a]&bit(t.b))||!(L[t.a]&bit(t.c))||!(L[t.b]&bit(t.c)))continue;
        const int nextSafe=safe+(!(openingForbidden&(bit(t.a)|bit(t.b)|bit(t.c))));
        if(nextSafe>=2)continue;
        const int vs[3]={t.a,t.b,t.c};
        bool used[2][3]={};
        for(int j=0;j<2;j++)for(int i=0;i<3;i++){
            const int u=vs[(i+1)%3], v=vs[(i+2)%3];
            used[j][i]=link[j][u]&bit(v);
            if(used[j][i]){link[j][u]^=bit(v);link[j][v]^=bit(u);}
        }
        toggle(t);
        const bool ok=packWithContacts(i+1,q+1,nextSafe);
        toggle(t);
        for(int j=0;j<2;j++)for(int i=0;i<3;i++)if(used[j][i]){
            const int u=vs[(i+1)%3], v=vs[(i+2)%3];
            link[j][u]^=bit(v);link[j][v]^=bit(u);
        }
        if(ok)return true;
    }
    return false;
}

bool oneIntactClass(Mask contacts){
    const Mask neighbors=contacts&intact;
    return !neighbors || !(neighbors&~classMask[label[first(neighbors)]]);
}

bool betterCut(int cost,Mask left){
    int gain[n+2];
    for(int v=0;v<n+2;v++){
        const int toLeft=pc(graph[v]&left);
        gain[v]=(left&bit(v))?2*toLeft-degree[v]:degree[v]-2*toLeft;
        if(cost-gain[v]<8)return true;
    }
    for(int v=1;v<n+2;v++)for(int w=0;w<v;w++){
        int correction=0;
        if(graph[v]&bit(w))correction=bool(left&bit(v))==bool(left&bit(w))?2:-2;
        if(cost-gain[v]-gain[w]+correction<8)return true;
    }
    return false;
}

bool contactPair(Mask a,Mask b){
    if(partialEdge&&(a&b))return false;
    if(!oneIntactClass(a)||!oneIntactClass(b))return false;
    if((a&core)&&(b&core))for(Mask shared=a&b&~core;shared;shared&=shared-1){
        const int p=first(shared);
        if(classHoles[p]<2 && !((a|b)&core&classMask[label[p]]))return false;
    }
    for(int i=0;i<5;i++){
        const int ai=pc(a&cutSide[i]), bi=pc(b&cutSide[i]);
        const int x=pc(a)-ai,y=pc(b)-bi;
        int extra=ai+bi+partialEdge;
        if(x+y+partialEdge<extra)extra=x+y+partialEdge;
        if(ai+y<extra)extra=ai+y;
        if(x+bi<extra)extra=x+bi;
        if(cutCost[i]+extra<8)return false;
    }
    ++fullContacts;
    for(int i=0;i<n;i++)graph[i]=H[i]|((a&bit(i))?bit(n):0)|((b&bit(i))?bit(n+1):0);
    graph[n]=a|(partialEdge?bit(n+1):0);
    graph[n+1]=b|(partialEdge?bit(n):0);
    for(int i=0;i<n+2;i++)degree[i]=pc(graph[i]);
    for(int i=0;i<5;i++){
        const int ai=pc(a&cutSide[i]),bi=pc(b&cutSide[i]);
        if(betterCut(cutCost[i]+ai+bi+partialEdge,cutSide[i]|bit(n)|bit(n+1)))return false;
        if(betterCut(cutCost[i]+pc(a)-ai+pc(b)-bi+partialEdge,cutSide[i]))return false;
        if(betterCut(cutCost[i]+ai+pc(b)-bi,cutSide[i]|bit(n)))return false;
        if(betterCut(cutCost[i]+pc(a)-ai+bi,cutSide[i]|bit(n+1)))return false;
    }
    openingForbidden=a|b;
    for(Mask contacts=(a|b)&core;contacts;contacts&=contacts-1)
        openingForbidden|=classMask[label[first(contacts)]];
    pairAnchors=0;
    for(int i=0;i<n;i++)if(admissible(i,n,n+1))pairAnchors|=bit(i);
    for(int j=0;j<2;j++){
        for(int i=0;i<n;i++)link[j][i]=0;
        for(int i=0;i<n;i++)for(Mask edges=L[i]&(bit(i)-1);edges;edges&=edges-1){
            int k=first(edges);
            if(admissible(i,k,n+j)){link[j][i]|=bit(k);link[j][k]|=bit(i);}
        }
    }
    actualCount=0;
    for(int i=0;i<triangle_count;i++){
        Triangle t=triangles[i];
        if(admissible(t.a,t.b,t.c))actualTriangles[actualCount++]=t;
    }
    return packWithContacts(0,0);
}

bool chooseSecond(Mask available,int remaining,Mask a,Mask current){
    if(!remaining)return contactPair(a,current);
    while(pc(available)>=remaining){
        const int v=first(available);
        available^=bit(v);
        const Mask unused=available&~H[v]&~((bit(v)&core)?core:0);
        if(chooseSecond(unused,remaining-1,a,current|bit(v)))return true;
    }
    return false;
}

bool chooseFirst(Mask available,int remaining,int second,Mask current){
    if(!remaining){
        const Mask all=bit(n)-1;
        return chooseSecond(partialEdge?all&~current:all,second,current,0);
    }
    while(pc(available)>=remaining){
        const int v=first(available);
        available^=bit(v);
        const Mask unused=available&~H[v]&~((bit(v)&core)?core:0);
        if(chooseFirst(unused,remaining-1,second,current|bit(v)))return true;
    }
    return false;
}

void tryContacts(){
    intact=0;
    for(int v=0;v<n;v++){
        const int i=label[v];
        classHoles[v]=pc((classMask[(i+4)%5]|classMask[(i+1)%5])&~H[v]);
        if(!classHoles[v])intact|=bit(v);
    }
    for(int i=0;i<5;i++){
        cutSide[i]=0;
        for(int v=0;v<n;v++){
            const int j=(label[v]-i+5)%5;
            if(j==0||j==1||j==3)cutSide[i]|=bit(v);
        }
        cutCost[i]=0;
        for(int v=0;v<n;v++){
            const Mask side=(cutSide[i]&bit(v))?cutSide[i]:~cutSide[i];
            cutCost[i]+=pc(H[v]&side&(bit(v)-1));
        }
    }
    for(int d=0;2*d<=borderEdges;d++)
        if(chooseFirst(bit(n)-1,d,borderEdges-d,0)){++openContacts;return;}
}

void test(){
    ++checked;
    int edges=0;
    for(int i=0;i<n;i++)L[i]=0;
    for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(!(H[i]&bit(j))&&pc(H[i]&H[j])<=1){
        L[i]|=bit(j);L[j]|=bit(i);++edges;
    }
    if(edges<goal)return;
    ++eligible_difficult;
    triangle_count=0;
    for(int i=0;i<n;i++)for(Mask x=L[i]&(bit(i)-1);x;x&=x-1){
        int j=first(x);
        for(Mask y=L[i]&L[j]&(bit(j)-1);y;y&=y-1)triangles[triangle_count++]={i,j,first(y)};
    }
    if(full(0,0,edges)){++open;tryContacts();}
}

Mask missingAt(int v){
    const int i=label[v];
    return (classMask[(i+4)%5]|classMask[(i+1)%5])&~H[v];
}

void omitLinks(int link,int total);

void omitRows(int link,int target,int after,Mask cols,const int* rows,const bool* tied,int count,int row,Mask minimum){
    if(target==0){if(!minimum)omitLinks(link+1,after);return;}
    if(target>(count-row)*pc(cols)||row==count)return;
    const int v=rows[row];
    Mask lowerTwins[n]={};
    for(Mask w=cols;w;w&=w-1){
        const int j=first(w);
        for(Mask p=cols&(bit(j)-1);p;p&=p-1){
            const int i=first(p);
            if(missingAt(i)==missingAt(j))lowerTwins[j]|=bit(i);
        }
    }
    Mask mask=0;
    do{
        const int size=pc(mask);
        if(mask<minimum||size>target)continue;
        bool legal=true;
        for(Mask w=mask;w;w&=w-1)if(lowerTwins[first(w)]&~mask){legal=false;break;}
        if(!legal)continue;
        H[v]^=mask;
        for(Mask w=mask;w;w&=w-1)H[first(w)]^=bit(v);
        omitRows(link,target-size,after,cols,rows,tied,count,row+1,row+1<count&&tied[row+1]?mask:0);
        for(Mask w=mask;w;w&=w-1)H[first(w)]^=bit(v);
        H[v]^=mask;
    }while((mask=(mask-cols)&cols)!=0);
}

void omitLinks(int i,int total){
    if(!total){test();return;}
    if(i==5)return;
    int later=0;
    for(int j=i+1;j<5;j++)later+=caps[j];
    const Mask cols=classMask[(i+1)%5]&~core;
    Mask pending=classMask[i]&~core;
    int rows[n],count=0;
    bool tied[n]={};
    while(pending){
        const int firstRow=first(pending);
        const Mask key=missingAt(firstRow);
        bool laterInGroup=false;
        for(Mask v=pending;v;v&=v-1){
            const int j=first(v);
            if(missingAt(j)!=key)continue;
            pending^=bit(j);
            rows[count]=j;
            tied[count++]=laterInGroup;
            laterInGroup=true;
        }
    }
    for(int part=total>later?total-later:0;part<=total&&part<=caps[i]&&part<=count*pc(cols);part++)
        omitRows(i,part,total-part,cols,rows,tied,count,0,0);
}

bool canonical(){
    for(int i=0;i<5;i++)for(int d=-1;d<=1;d+=2){
        for(int j=0;j<5;j++){
            int v=a[(i+d*j+5)%5];
            if(v<a[j])return false;
            if(v>a[j])break;
        }
    }
    return true;
}

void assign(int index,int rest){
    if(index==4){
        a[index]=rest;
        if(rest<=0||!canonical())return;
        for(int i=0;i<5;i++){
            int x=a[i]*a[(i+1)%5];
            if(x<cutFloor)return;
            caps[i]=x-cutFloor;
        }
        int v=0;
        core=0;
        for(int i=0;i<5;i++){
            core|=bit(v);
            classMask[i]=0;
            for(int j=0;j<a[i];j++){
                classMask[i]|=bit(v);
                label[v++]=i;
            }
        }
        for(int i=0;i<n;i++)H[i]=0;
        last=0;
        long long all=0;
        for(int i=0;i<n;i++)for(int j=0;j<i;j++){
            int d=label[i]-label[j];
            if(d!=1&&d!=4)continue;
            H[i]|=bit(j);H[j]|=bit(i);++all;
            if(!(core&(bit(i)|bit(j))))++last;
        }
        m=int(all)-leaveTarget;
        if(m>=0&&m<=last){++shapes;omitLinks(0,m);}
        return;
    }
    for(int i=1;i<=rest-(4-index);i++){
        a[index]=i;
        assign(index+1,rest-i);
    }
}

int main(int argc,char**argv){
    if(argc!=2&&argc!=4)return 2;
    int limit=atoi(argv[1]);
    for(int h=58;h<=59;h++)for(int eta=0;eta<=1;eta++){
        if(argc==4&&(h!=atoi(argv[2])||eta!=atoi(argv[3])))continue;
        int g=limit;
        borderEdges=g;partialEdge=eta;
        goal=13+eta;
        cutFloor=8-g/2;
        leaveTarget=h-g-eta;
        checked=eligible_difficult=open=shapes=fullContacts=openContacts=0;
        assign(0,17);
        printf("ROW %d %d %d %d %lld %lld %lld %lld %lld\n",h,g,eta,shapes,checked,eligible_difficult,open,fullContacts,openContacts);
        fflush(nullptr);
    }
}
