// Claim P: cyclically reduced words with exponent sums (d,0): |tr W| >= tr A^d, for crossing pairs with mu<=2.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int L; int w[32]; double M[4][4]; // letters 0=a 1=A(a^-1) 2=b 3=B
long tot[3], viol[3]; double worst[3]; int wbest[3][32], wlen[3];
double Tr[3]; double ell_min; long ell_cnt;
int inv(int c){return c^1;}
void eval(int len){
  int ea=0,eb=0; for(int i=0;i<len;i++){ if(w[i]==0)ea++; if(w[i]==1)ea--; if(w[i]==2)eb++; if(w[i]==3)eb--; }
  if(inv(w[0])==w[len-1]) return;
  double P[4]={1,0,0,1};
  for(int i=0;i<len;i++){ double *Q=M[w[i]]; double R[4]={P[0]*Q[0]+P[1]*Q[2],P[0]*Q[1]+P[1]*Q[3],P[2]*Q[0]+P[3]*Q[2],P[2]*Q[1]+P[3]*Q[3]}; for(int k=0;k<4;k++)P[k]=R[k]; }
  double t=fabs(P[0]+P[3]);
  if(eb==0 && ea>=1 && ea<=2){ int d=ea; tot[d]++; double ratio=t/Tr[d]; if(ratio<1-1e-10){viol[d]++;} if(ratio<worst[d]){worst[d]=ratio; wlen[d]=len; for(int i=0;i<len;i++) wbest[d][i]=w[i];} }
}
void rec(int len, int maxlen){
  if(len>0) eval(len);
  if(len==maxlen) return;
  for(int c=0;c<4;c++){ if(len>0 && c==inv(w[len-1])) continue; w[len]=c; rec(len+1,maxlen); }
}
int main(int argc,char**argv){
  double mu_lo=atof(argv[1]), mu_hi=atof(argv[2]); int maxlen=atoi(argv[3]); int trials=atoi(argv[4]);
  srand(7); worst[1]=worst[2]=1e9;
  for(int tr=0;tr<trials;tr++){
    double lam,r,p,q,mu,x,y,z;
    do{ lam=1+3.0*rand()/RAND_MAX; p=0.3+3.0*rand()/RAND_MAX;
        double mut=mu_lo+(mu_hi-mu_lo)*rand()/RAND_MAX; r=sqrt(4-mut)/(lam-1/lam); q=(1+r*r)/p;
        x=lam+1/lam; y=p+q; z=lam*p+q/lam; mu=x*x+y*y+z*z-x*y*z; } while(y<=2);
    double A[4]={lam,0,0,1/lam}, Ai[4]={1/lam,0,0,lam}, B[4]={p,r,r,q}, Bi[4]={q,-r,-r,p};
    for(int k=0;k<4;k++){M[0][k]=A[k];M[1][k]=Ai[k];M[2][k]=B[k];M[3][k]=Bi[k];}
    Tr[1]=lam+1/lam; Tr[2]=lam*lam+1/(lam*lam);
    rec(0,maxlen);
  }
  const char*s="aAbB";
  for(int d=1;d<=2;d++){ printf("class (%d,0): words %ld violations %ld worst ratio %.6f  word ",d,tot[d],viol[d],worst[d]); for(int i=0;i<wlen[d];i++)putchar(s[wbest[d][i]]); printf("\n"); }
}
