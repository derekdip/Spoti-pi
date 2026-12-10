#include <stdio.h>
int N,w[64];
int gcd(int a,int b){return b?gcd(b,a%b):a;}
int canon(){for(int s=1;s<N;s++)for(int t=0;t<N;t++){int a=w[(s+t)%N],b=w[t];if(a<b)return 0;if(a>b)break;}return 1;}
int balanced(){for(int l=1;l<N;l++){int mn=99,mx=-1;for(int s=0;s<N;s++){int c=0;for(int t=0;t<l;t++)c+=w[(s+t)%N];if(c<mn)mn=c;if(c>mx)mx=c;}if(mx-mn>1)return 0;}return 1;}
int main(){
 for(N=3;N<=24;N++){long unb=0,ok=0; int m1;
  for(long m=0;m<(1L<<N);m++){int ones=__builtin_popcountl(m);if(ones==0||ones==N||gcd(ones,N)!=1)continue;
   for(int t=0;t<N;t++)w[t]=(m>>t)&1; if(!canon()||balanced())continue; unb++;
   /* H(t)=N*h(t)=N*#ones(prefix t) - t*ones (integer scaling) */
   long H[64]; H[0]=0; for(int t=0;t<N;t++) H[t+1]=H[t]+N*w[t]-ones;
   int x=0; for(int t=1;t<N;t++) if(H[t]>H[x]) x=t;
   int p=(x-1+N)%N; if(!(w[p]==1&&w[x]==0)) continue;
   int P=0,mn=99,mx=-99; for(int l=1;l<N;l++){P+=w[((p-(l-1))%N+N)%N]-w[(p+l)%N]; if(P<mn)mn=P; if(P>mx)mx=P;}
   if(mn>=1&&mx>=2) ok++; }
  printf("N=%d coprime unbalanced %ld  argmax-h swap is strict WM: %ld\n",N,unb,ok); fflush(stdout);}
}
