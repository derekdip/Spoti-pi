#include <stdio.h>
#include <string.h>
int N; int w[64];
int canon(){ /* is w lexicographically minimal among rotations */
  for(int s=1;s<N;s++){ for(int t=0;t<N;t++){ int a=w[(s+t)%N], b=w[t]; if(a<b) return 0; if(a>b) break; } }
  return 1; }
int primitive(){ for(int p=1;p<N;p++) if(N%p==0){ int ok=1; for(int t=0;t<N;t++) if(w[t]!=w[(t+p)%N]){ok=0;break;} if(ok) return 0;} return 1; }
int balanced(){ for(int l=1;l<N;l++){ int mn=99,mx=-1; for(int s=0;s<N;s++){ int c=0; for(int t=0;t<l;t++) c+=w[(s+t)%N]; if(c<mn)mn=c; if(c>mx)mx=c;} if(mx-mn>1) return 0;} return 1; }
int goodbond(){ /* bond between p and p+1 with w[p]!=w[p+1]; walk P(l)=sum_{s<l} (w[p-s]-w[p+1+s]) must be >=1 (if w[p]=1) or <=-1 (if w[p]=0) for all l<N */
  for(int p=0;p<N;p++){ int a=w[p], b=w[(p+1)%N]; if(a==b) continue; int sg = a? 1:-1, P=0, ok=1;
    for(int l=1;l<N;l++){ P += w[((p-(l-1))%N+N)%N] - w[(p+l)%N]; if(sg*P<1){ok=0;break;} }
    if(ok) return 1; }
  return 0; }
int main(){
  for(N=3;N<=22;N++){ long words=0, unb=0, fail=0; 
    for(long m=0;m<(1L<<N);m++){ for(int t=0;t<N;t++) w[t]=(m>>t)&1;
      int ones=__builtin_popcountl(m); if(ones==0||ones==N) continue;
      if(!canon()||!primitive()) continue; words++;
      if(balanced()) continue; unb++;
      if(!goodbond()){ fail++; if(fail<=3){ printf("  no good bond N=%d: ",N); for(int t=0;t<N;t++) printf("%d",w[t]); printf("\n");} } }
    printf("N=%d primitive necklaces %ld unbalanced %ld without WM swap %ld\n",N,words,unb,fail); fflush(stdout);}
}
