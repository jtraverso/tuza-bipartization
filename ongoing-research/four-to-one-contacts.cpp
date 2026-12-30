// Four pairwise intersecting triples opposite one triangle at order 19.
// See ORDER19-100-CUT-BRIDGE.md for the finite search and its hypotheses.
extern "C" int printf(const char*,...);
extern "C" int atoi(const char*);
extern "C" void exit(int);
extern "C" int fflush(void*);
#define countr_zero __builtin_ctz
#define popcount __builtin_popcount
using M=unsigned;
M bit(int i){return 1u<<i;}
int pc(M s){return popcount(s);}
int a,b,crossingTarget;
int leaveSize;
M R[24],C[24],Ar[24],A[4];
bool selected(int i,int j){return Ar[i]&Ar[j];}
void visit(int X){
    printf("UNRESOLVED h=%d x=%d u=%d\n",leaveSize,X,a-6);
    exit(1);
}
// Columns on the six triangle positions. A witness may be duplicated only
// on the same pair, and its two columns then have disjoint U-neighborhoods.
int u,v;
int capBudget;
long long columnForms=0,rowForms=0;
M eligibleA[24],eligibleB[3];
int possibleA,possibleV;
struct Wits{M pair[4]={};int hits[4]={};};
bool insertWitness(Wits& state,M mask){
    for(int k=0;k<4;k++){
        M h=mask&A[k];
        if(pc(h)<2)continue;
        if(state.hits[k]&&(state.hits[k]==2||pc(h)==3||state.pair[k]!=h))return false;
        state.pair[k]=h;
        state.hits[k]++;
    }
    return true;
}
bool witnessColumns(){
    M allcols[12]={};
    for(int j=0;j<b;j++)allcols[j]=C[j]&63u;
    Wits all;
    for(int j=0;j<b;j++)if(!insertWitness(all,allcols[j]))return false;
    for(int k=0;k<4;k++)if(all.hits[k]==2){
        M common=(1u<<a)-1;
        for(int j=0;j<b;j++)if(pc(allcols[j]&A[k])>=2)common&=C[j];
        if(common!=all.pair[k])return false;
    }
    return true;
}
void chooseB(int row,int left,int usedExtra,M firstBase,M usedColors){
    if(left<0||left>a-row+2-usedExtra)return;
    if(possibleA+possibleV+pc(eligibleB[0])+pc(eligibleB[1])+pc(eligibleB[2])<leaveSize-crossingTarget)return;
    if(row==a){
        if(left||!witnessColumns())return;
        for(int i=0;i<a;i++)if(pc(R[i]&7u)>1)
            for(int j=0;j<i;j++)if(pc(R[j]&7u)>1&&(R[i]&R[j])!=firstBase)return;
        visit(crossingTarget);
        return;
    }
    for(M z=0;z<8;z++){
        int k=pc(z);
        if(k>=2&&usedExtra&&(usedExtra!=1||z!=firstBase))continue;
        if(row>6&&(R[row]>>3)==(R[row-1]>>3)&&z<(R[row-1]&7u))continue;
        if(k>left)continue;
        M nextColors=usedColors|z;
        if(nextColors!=bit(pc(nextColors))-1)continue;
            M prior[3]={eligibleB[0],eligibleB[1],eligibleB[2]};
        M blocked=0;
        for(int j=0;j<3;j++)if(z&bit(j)){
            blocked|=C[j]&eligibleA[row];
            C[j]|=bit(row);
            eligibleB[j]&=~(R[row]>>3);
        }
        possibleA-=pc(blocked);
        R[row]|=z;
        bool legal=true;
        Wits tmp;
        for(int j=0;j<b;j++)if(!insertWitness(tmp,C[j]&63u)){legal=false;break;}
        if(legal)chooseB(row+1,left-k,usedExtra+(k>=2?k-1:0),k>=2?z:firstBase,nextColors);
        for(int j=0;j<3;j++){
            if(z&bit(j))C[j]^=bit(row);
            eligibleB[j]=prior[j];
        }
        possibleA+=pc(blocked);
        R[row]^=z;
    }
}
void chooseU(int row,unsigned first,int left,int g){
    if(left<0||left>(a-row)*v)return;
    if(row==a){
        if(left)return;
        if(!witnessColumns())return;
        ++rowForms;
        possibleA=possibleV=0;
        for(int i=0;i<a;i++){
            eligibleA[i]=0;
            for(int j=0;j<i;j++)if(!selected(i,j)&&!(R[i]&R[j]))eligibleA[i]|=bit(j);
            possibleA+=pc(eligibleA[i]);
        }
        for(int i=3;i<b;i++)for(int j=3;j<i;j++)if(!(C[i]&C[j]))++possibleV;
        for(int j=0;j<3;j++)eligibleB[j]=bit(v)-1;
        chooseB(0,u+8-g,0,0,0);return;
    }
    for(M miss=first;miss<bit(v);miss++){
        int d=pc(miss);
        if(d>left)continue;
        M contacts=(bit(v)-1)^miss;
        R[row]=contacts<<3;
        for(M q=contacts;q;q&=q-1)C[3+countr_zero(q)]|=bit(row);
        chooseU(row+1,miss,left-d,g);
        for(M q=contacts;q;q&=q-1)C[3+countr_zero(q)]^=bit(row);
        R[row]=0;
    }
}
void chooseV(int col,M first,Wits state,int contact,int ell,int g){
    const int remaining=v-col;
    if(remaining==0){
        if(contact)return;
        ++columnForms;
        chooseU(6,0,ell,g);return;
    }
    int spent=0;
    for(int j=0;j<4;j++)spent+=state.hits[j]+(state.pair[j]==A[j]);
    if(contact<0||contact>2*remaining+(8-spent)/2)return;
    for(M mask=first;mask<64;mask++){
        int d=pc(mask);
        if(d>contact)continue;
        Wits next=state;
        if(!insertWitness(next,mask))continue;
        if(ell<u&&(next.hits[0]==2||next.hits[1]==2||next.hits[2]==2||next.hits[3]==2))continue;
        C[col+3]=mask;
        for(M q=mask;q;q&=q-1)R[countr_zero(q)]|=bit(col+3);
        chooseV(col+1,mask,next,contact-d,ell,g);
        for(M q=mask;q;q&=q-1)R[countr_zero(q)]^=bit(col+3);
        C[col+3]=0;
    }
}
int main(int argc,char** argv){
    if(argc!=3)return 2;
    leaveSize=atoi(argv[1]);crossingTarget=atoi(argv[2]);
    if((leaveSize!=58&&leaveSize!=59)||crossingTarget<leaveSize-7||crossingTarget>52)return 2;
    int point=0;
    for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){
        Ar[point]=bit(i)|bit(j);
        A[i]|=bit(point);A[j]|=bit(point);
        ++point;
    }
    for(u=4;u<=5;u++){
        a=u+6;b=19-a;v=b-3;
        capBudget=52-crossingTarget;
        for(int ell=0;ell<=capBudget;ell++)for(int g=0;g<=capBudget-ell;g++){
            int d=capBudget-ell-g;
            chooseV(0,0,{},2*v+4-d,ell,g);
            printf("ROW h=%d x=%d u=%d l=%d g=%d d=%d columns=%lld rectangles=%lld unresolved=0\n",
                   leaveSize,crossingTarget,u,ell,g,d,columnForms,rowForms);
            fflush(nullptr);
            columnForms=rowForms=0;
        }
    }
}
