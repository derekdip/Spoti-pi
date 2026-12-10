#include <stdio.h>
#include <stdlib.h>
int N,w[64],v[64];
int gcd(int a,int b){return b?gcd(b,a%b):a;}
int canon(){for(int s=1;s<N;s++)for(int t=0;t<N;t++){int a=w[(s+t)%N],b=w[t];if(a<b)return 0;if(a>b)break;}return 1;}
int primitive(){for(int p=1;p<N;p++)if(N%p==0){int ok=1;for(int t=0;t<N;t++)if(w[t]!=w[(t+p)%N]){ok=0;break;}if(ok)return 0;}return 1;}
int balanced(){for(int l=1;l<N;l++){int mn=99,mx=-1;for(int s=0;s<N;s++){int c=0;for(int t=0;t<l;t++)c+=w[(s+t)%N];if(c<mn)mn=c;if(c>mx)mx=c;}if(mx-mn>1)return 0;}return 1;}
int cmpi(const void*a,const void*b){return *(int*)b-*(int*)a;}
int wm(int*A,int*B){ /* B window-majorized by A, strict somewhere */ int strict=0;
 for(int l=1;l<N;l++){int ca[64],cb[64];for(int s=0;s<N;s++){ca[s]=cb[s]=0;for(int t=0;t<l;t++){ca[s]+=A[(s+t)%N];cb[s]+=B[(s+t)%N];}}
  qsort(ca,N,sizeof(int),cmpi);qsort(cb,N,sizeof(int),cmpi);int sa=0,sb=0;for(int s=0;s<N;s++){sa+=ca[s];sb+=cb[s];if(sb>sa)return 0;if(sb<sa)strict=1;}}
 return strict?1:2;}
int main(){
 for(N=4;N<=20;N++){long unb=0,ok=0,neutral=0;
  for(long m=0;m<(1L<<N);m++){int ones=__builtin_popcountl(m);if(ones==0||ones==N||gcd(ones,N)==1)continue;
   for(int t=0;t<N;t++)w[t]=(m>>t)&1; if(!canon()||!primitive()||balanced())continue; unb++;
   long H[64];H[0]=0;for(int t=0;t<N;t++)H[t+1]=H[t]+N*w[t]-ones;
   long hm=H[0];for(int t=1;t<N;t++)if(H[t]>hm)hm=H[t];
   for(int t=0;t<N;t++)v[t]=w[t];
   for(int x=0;x<N;x++) if(H[x]==hm){int p=(x-1+N)%N; v[p]=0; v[x]=1;}
   int r=wm(w,v); if(r==1)ok++; else if(r==2)neutral++;}
  printf("N=%d gcd>1 primitive unbalanced %ld  all-maxima swap strict WM %ld  neutral %ld\n",N,unb,ok,neutral);fflush(stdout);}
}
