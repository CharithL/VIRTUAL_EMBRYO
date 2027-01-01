#include<bits/stdc++.h>
using namespace std;
struct Row{int a,t,p;};
int main(int argc,char**argv){for(int k=1;k<argc;k++){
ifstream f(argv[k]);string s;getline(f,s);int wide=s.find("parent_id")!=string::npos;vector<Row>r;r.reserve(22000000);
while(getline(f,s)){char*e;int a=strtol(s.c_str(),&e,10),t=atoi(e+1);auto j=s.rfind(',');if(wide)j=s.rfind(',',j-1);r.push_back({a,t,atoi(s.c_str()+j+1)});}
sort(r.begin(),r.end(),[](Row x,Row y){return tie(x.a,x.t)<tie(y.a,y.t);});
map<int,pair<int,int>>d;map<int,vector<int>>b;int dup=0,gap=0,change=0;
for(int i=0;i<r.size();i++){auto [a,t,p]=r[i];if(!i||r[i-1].a!=a){d[a]={t,t};if(p!=-1)b[p].push_back(t);}else{int z=t-r[i-1].t;dup+=z==0;gap+=z>1;change+=p!=r[i-1].p;d[a].second=t;}}
int miss=0,err=0;map<int,int>degree;for(auto &[p,v]:b){if(!d.count(p)){miss+=v.size();continue;}bool valid=true;for(int t:v)if(t!=d[p].second+1){err++;valid=false;}if(valid)degree[v.size()]++;}
cout<<argv[k]<<" missing "<<miss<<" nonadj "<<err<<" dup gap change "<<dup<<" "<<gap<<" "<<change<<" children: ";for(auto [n,m]:degree)cout<<n<<"="<<m<<" ";cout<<endl;
for(int t:{100,200,300}){int total=0,kept=0;for(auto [a,x]:d)if(x.first<=t&&x.second>=t){total++;kept+=x.second>=t+30;}cout<<t<<" "<<total<<" "<<kept<<endl;}
}}
