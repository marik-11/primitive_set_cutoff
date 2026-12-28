#include <bits/stdc++.h>
using namespace std;
using I=int64_t;
void require(bool b){if(!b)throw runtime_error("invalid flow audit");}
struct Link {int to;I cap;};
struct Flow {
 int n,S,T;vector<vector<int>> ad; vector<Link> links; vector<int> L,it,Q;
 void arc(int u,int v,I c){
  require(c>=0);ad[u].push_back(links.size());links.push_back({v,c});
  ad[v].push_back(links.size());links.push_back({u,0});
 }
 Flow(int k):n(2*k+2),S(n-2),T(n-1),ad(n),L(n),it(n),Q(n){}
 bool bfs(){
  fill(L.begin(),L.end(),-1);Q[0]=T;L[T]=0;int b=0,e=1;
  while(b<e){
   int v=Q[b++];
   for(int a:ad[v]) if(links[a^1].cap){
    int u=links[a].to;
    if(L[u]<0)L[u]=L[v]+1,Q[e++]=u;
   }
  }
  fill(it.begin(),it.end(),0);
  return L[S]>=0;
 }
 I push(int u,I room){
  if(u==T)return room;
  for(int& i=it[u];i<(int)ad[u].size();++i){
   int a=ad[u][i];Link& z=links[a];
   if(z.cap&& L[z.to]==L[u]-1){
    I f=push(z.to,min(room,z.cap));
    if(f){z.cap-=f;links[a^1].cap+=f;return f;}
   }
  }
  return 0;
 }
};
int main(int argc,char**argv){
 require(argc==3);
 for(int ai=1;ai<argc;ai++){
  ifstream f(argv[ai]);int N;require(bool(f>>N)&&N==(ai==1?97:1));I total=0;
  for(int tst=0;tst<N;tst++){
   int n;require(bool(f>>n)&&n==(ai==1?610:459880));vector<I>a(n),d(n),in(n),out(n);vector<int> key(n);
   unordered_map<int,int> idx;Flow g(n);I need=0,budget=0;
   for(int i=0;i<n;++i){
    f>>key[i]>>a[i]>>d[i];require(f&&key[i]>0&&idx.emplace(key[i],i).second);
    require(a[i]>-10000000000000000LL && a[i]<10000000000000000LL);
    require(d[i]>=0 && d[i]<10000000000000000LL);
    I r=max<I>(0,d[i]-a[i]);need+=r;budget+=max(a[i],d[i]);
    require(need<100000000000000000LL && budget<100000000000000000LL);
    if(r)g.arc(i,g.T,r);
    if(max(a[i],d[i]))g.arc(g.S,n+i,max(a[i],d[i]));
   }
   for(int i=0;i<n;i++)g.arc(i,n+i,need);
   for(int i=n-1;i>=0;i--){
    int h=key[i];
    for(int p=2;p<=h/p;p++)if(h%p==0){
     if(idx.count(key[i]/p))g.arc(i+n,idx.at(key[i]/p),need);
     do h/=p;while(h%p==0);
    }
    if(h!=1&&idx.count(key[i]/h))g.arc(i+n,idx.at(key[i]/h),need);
   }
   I val=0;
   while(g.bfs())while(I z=g.push(g.S,need))val+=z;
   require(val==need);
   for(int j=0;j<(int)g.links.size();j+=2){
    int i=g.links[j+1].to-n,k=g.links[j].to;
    if(i<0||i>=n||k>=n)continue;
    require(key[i]>key[k]&&key[i]%key[k]==0);
    I x=g.links[j+1].cap;require(x>=0);out[i]+=x;in[k]+=x;
   }
   for(int i=0;i<n;i++)require(a[i]+in[i]>=max(d[i],out[i]));
   total+=n;
  }
  f>>ws;require(f.eof());
  cout<<argv[ai]<<": "<<N<<" tests; local inequalities hold at all "<<total<<" labels"<<endl;
 }
}
