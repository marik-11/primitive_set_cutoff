#include <iostream>
#include <vector>
#include <map>
#include <queue>
#include <algorithm>
#include <stdexcept>
using namespace std;
using ll=long long;
void check(bool b){ if(!b)throw runtime_error("flow certificate failure"); }
struct E{int j,k;ll c,initial;};
vector<vector<E>> g;
vector<int> l,ptr;
void edge(int i,int j,ll c){
 check(c>=0 && i!=j);
 g[i].push_back({j,(int)g[j].size(),c,c});
 g[j].push_back({i,(int)g[i].size()-1,0,0});
}
ll dfs(int i,int t,ll d){
    if(i==t) return d;
    ll f=0;
    for(int &k=ptr[i]; k<(int)g[i].size(); ++k){
        auto &e=g[i][k];
        if(e.c && l[e.j]==l[i]+1){
            ll x=dfs(e.j,t,min(d-f,e.c));
            e.c-=x;
            g[e.j][e.k].c+=x;
            f+=x;
            if(f==d) break;
        }
    }
    return f;
}
ll flow(int s,int t){
    ll res=0;
    while(true){
        l.assign(g.size(),-1);
        queue<int> q;
        q.push(s);
        l[s]=0;
        while(!q.empty()){
            int i=q.front();
            q.pop();
            for(auto e:g[i]){
                if(e.c && l[e.j]<0){
                    l[e.j]=l[i]+1;
                    q.push(e.j);
                }
            }
        }
        if(l[t]<0) return res;
        ptr.assign(g.size(),0);
        res+=dfs(s,t,1000000000000000000LL);
    }
}
int main(){
    int batches;check(bool(cin>>batches));
    for(int test=0;test<batches;++test){
        int N; check(bool(cin>>N) && N>0);
        int s=2*N,t=s+1; g.clear(); g.resize(t+1);
        map<int,int> idx;
        ll goal=0,budget=0;
        for(int i=0;i<N;i++){
            int n;ll a,d;check(bool(cin>>n>>a>>d));
            check(n>0 && idx.emplace(n,i).second && d>=0);
            check(a>-10000000000000000LL && a<10000000000000000LL && d<10000000000000000LL);
            ll sink=d+max(-a,0LL);
            edge(s,i,max(a,0LL));edge(i,t,sink);edge(s,i+N,d);edge(i,i+N,100000000000000000LL);
            goal+=sink;budget+=max(a,0LL)+d;
            check(goal<100000000000000000LL && budget<100000000000000000LL);
        }
        for(auto [n,i]:idx){
            int m=n;
            for(int p=2;p<=m/p;p++)if(m%p==0){
                if(idx.count(n/p))edge(i+N,idx.at(n/p),goal);
                while(m%p==0)m/=p;
            }
            if(m>1 && idx.count(n/m))edge(i+N,idx.at(n/m),goal);
        }
        ll f=flow(s,t);
        for(int i=0;i<=t;i++){
            __int128 net=0;
            for(int k=0;k<(int)g[i].size();k++){
                E e=g[i][k],b=g.at(e.j).at(e.k);
                check(e.c>=0 && b.j==i && b.k==k && e.c+b.c==e.initial+b.initial);
                net+=e.initial-e.c;
            }
            check(net==(i==s ? f : i==t ? -f : 0));
        }
        if(f!=goal){cerr<<"FAIL "<<test<<" deficit "<<goal-f<<"\n";return 1;}
        if(test==batches-1)cout<<batches<<" network(s) verified, "<<N<<" labels each, last demand "<<goal<<endl;
    }
}
