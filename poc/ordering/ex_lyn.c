#include <stdio.h>
int N,w[64];
int gcd(int a,int b){return b?gcd(b,a%b):a;}
int canon(){for(int s=1;s<N;s++)for(int t=0;t<N;t++){int a=w[(s+t)%N],b=w[t];if(a<b)return 0;if(a>b)break;}return 1;}
int balanced(){for(int l=1;l<N;l++){int mn=99,mx=-1;for(int s=0;s<N;s++){int c=0;for(int t=0;t<l;t++)c+=w[(s+t)%N];if(c<mn)mn=c;if(c>mx)mx=c;}if(mx-mn>1)return 0;}return 1;}
int good(int p){int a=w[p],b=w[(p+1)%N];if(a==b)return 0;int sg=a?1:-1,P=0;for(int l=1;l<N;l++){P+=w[((p-(l-1))%N+N)%N]-w[(p+l)%N];if(sg*P<1)return 0;}return 1;}
int rotcmp(int s1,int s2){for(int t=0;t<N;t++){int a=w[(s1+t)%N],b=w[(s2+t)%N];if(a!=b)return a-b;}return 0;}
int main(){
 for(N=3;N<=24;N++){long unb=0,lyn=0,mx=0,either=0;
  for(long m=0;m<(1L<<N);m++){int ones=__builtin_popcountl(m);if(ones==0||ones==N||gcd(ones,N)!=1)continue;
   for(int t=0;t<N;t++)w[t]=(m>>t)&1; if(!canon())continue; if(balanced())continue; unb++;
   int smin=0,smax=0;for(int s=1;s<N;s++){if(rotcmp(s,smin)<0)smin=s;if(rotcmp(s,smax)>0)smax=s;}
   int g1=good((smin-1+N)%N), g2=good((smax-1+N)%N); lyn+=g1; mx+=g2; either+=(g1||g2);
   if(!g1&&!g2&&either-unb>-3){printf("  neither N=%d: ",N);for(int t=0;t<N;t++)printf("%d",w[t]);printf("\n");}}
  printf("N=%d coprime unbalanced %ld  Lyndon-bond good %ld  max-rot-bond good %ld  either %ld\n",N,unb,lyn,mx,either);fflush(stdout);}
}
