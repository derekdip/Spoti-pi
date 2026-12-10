// all classes (ea,eb) with |ea|,|eb| small: compare |tr W| with tr of Christoffel word of (|ea|,|eb|) built from A^{sgn},B^{sgn}
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int w[32]; double M[4][4]; const char*S="aAbB";
long tot,viol; double worst=1e9; int wb[32],wl; int bea,beb; double bmu;
double trC(int m,int n,int sa,int sb){ // Christoffel word with m a's (sign sa), n b's (sign sb)
  int N=m+n; double P[4]={1,0,0,1};
  for(int t=0;t<N;t++){ int isA=((t+1)*m)/N-(t*m)/N; double*Q= isA? M[sa>0?0:1] : M[sb>0?2:3];
    double R[4]={P[0]*Q[0]+P[1]*Q[2],P[0]*Q[1]+P[1]*Q[3],P[2]*Q[0]+P[3]*Q[2],P[2]*Q[1]+P[3]*Q[3]}; for(int k=0;k<4;k++)P[k]=R[k]; }
  return fabs(P[0]+P[3]); }
double mu_cur; int minab;
void eval(int len){
  if((w[0]^1)==w[len-1]) return;
  int ea=0,eb=0; for(int i=0;i<len;i++){ if(w[i]==0)ea++; if(w[i]==1)ea--; if(w[i]==2)eb++; if(w[i]==3)eb--; }
  if(ea<0||eb<0) return; if(ea==0&&eb==0) return;
  if(minab && (ea==0||eb==0)) return;
  double P[4]={1,0,0,1};
  for(int i=0;i<len;i++){ double*Q=M[w[i]]; double R[4]={P[0]*Q[0]+P[1]*Q[2],P[0]*Q[1]+P[1]*Q[3],P[2]*Q[0]+P[3]*Q[2],P[2]*Q[1]+P[3]*Q[3]}; for(int k=0;k<4;k++)P[k]=R[k]; }
  double t=fabs(P[0]+P[3]), c=trC(ea,eb,1,1); tot++;
  if(t<c*(1-1e-10)) viol++;
  if(t/c<worst){worst=t/c; wl=len; for(int i=0;i<len;i++)wb[i]=w[i]; bea=ea; beb=eb; bmu=mu_cur;}
}
void rec(int len,int maxlen){ if(len>0) eval(len); if(len==maxlen) return; for(int c=0;c<4;c++){ if(len>0&&c==(w[len-1]^1)) continue; w[len]=c; rec(len+1,maxlen);} }
int main(int argc,char**argv){
  double lo=atof(argv[1]),hi=atof(argv[2]); int maxlen=atoi(argv[3]),trials=atoi(argv[4]); minab=atoi(argv[5]); srand(11);
  for(int tr=0;tr<trials;tr++){ double lam,p,q,r,x,y,z;
    do{ lam=1+3.0*rand()/RAND_MAX; p=0.3+3.0*rand()/RAND_MAX; double mut=lo+(hi-lo)*rand()/RAND_MAX; r=sqrt(4-mut)/(lam-1/lam); q=(1+r*r)/p; x=lam+1/lam;y=p+q;z=lam*p+q/lam; mu_cur=x*x+y*y+z*z-x*y*z;}while(y<=2);
    double A[4]={lam,0,0,1/lam},Ai[4]={1/lam,0,0,lam},B[4]={p,r,r,q},Bi[4]={q,-r,-r,p};
    for(int k=0;k<4;k++){M[0][k]=A[k];M[1][k]=Ai[k];M[2][k]=B[k];M[3][k]=Bi[k];}
    rec(0,maxlen); }
  printf("mu in [%g,%g], len<=%d, %s: words %ld violations %ld worst %.5f class (%d,%d) mu=%.4f word ",lo,hi,maxlen,minab?"m,n>=1":"all classes incl (d,0),(0,d)",tot,viol,worst,bea,beb,bmu);
  for(int i=0;i<wl;i++)putchar(S[wb[i]]); printf("\n"); }
