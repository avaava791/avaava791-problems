// torus polyomino tiling via DLX (decision). usage: dlx m n x1 y1 x2 y2 ... (piece cells), free orientations
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 200000
int L[MAXN],R[MAXN],U[MAXN],D[MAXN],Cc[MAXN],S[1024]; int nn; long long nodes;
int m,n,k; int px[16],py[16];
int ors[8][16][2],no=0;
void addcol_init(int nc){for(int i=0;i<=nc;i++){L[i]=i-1;R[i]=i+1;U[i]=D[i]=i;S[i]=0;Cc[i]=i;}L[0]=nc;R[nc]=0;nn=nc+1;}
void addrow(int*cols,int c){int first=-1;for(int i=0;i<c;i++){int col=cols[i]+1;int x=nn++;Cc[x]=col;U[x]=U[col];D[x]=col;D[U[col]]=x;U[col]=x;S[col]++;
 if(first<0){first=x;L[x]=R[x]=x;}else{L[x]=L[first];R[x]=first;R[L[first]]=x;L[first]=x;}}}
void cover(int c){L[R[c]]=L[c];R[L[c]]=R[c];for(int i=D[c];i!=c;i=D[i])for(int j=R[i];j!=i;j=R[j]){U[D[j]]=U[j];D[U[j]]=D[j];S[Cc[j]]--;}}
void uncover(int c){for(int i=U[c];i!=c;i=U[i])for(int j=L[i];j!=i;j=L[j]){S[Cc[j]]++;U[D[j]]=j;D[U[j]]=j;}L[R[c]]=c;R[L[c]]=c;}
int search(){nodes++; if(R[0]==0)return 1; int c=R[0],best=S[c];for(int j=R[c];j!=0;j=R[j])if(S[j]<best){best=S[j];c=j;}
 if(best==0)return 0; cover(c); for(int r=D[c];r!=c;r=D[r]){for(int j=R[r];j!=r;j=R[j])cover(Cc[j]); if(search()){return 1;} for(int j=L[r];j!=r;j=L[j])uncover(Cc[j]);} uncover(c); return 0;}
int cmpi(const void*a,const void*b){return *(int*)a-*(int*)b;}
int main(int argc,char**argv){m=atoi(argv[1]);n=atoi(argv[2]);k=(argc-3)/2;for(int i=0;i<k;i++){px[i]=atoi(argv[3+2*i]);py[i]=atoi(argv[4+2*i]);}
 // orientations
 char seen[8][64]; int nseen=0; 
 for(int f=0;f<2;f++)for(int r=0;r<4;r++){int q[16][2];for(int i=0;i<k;i++){int x=px[i],y=py[i];if(f){int t=x;x=y;y=t;}for(int t=0;t<r;t++){int nx=y,ny=-x;x=nx;y=ny;}q[i][0]=x;q[i][1]=y;}
  int mx=99,my=99;for(int i=0;i<k;i++){if(q[i][0]<mx)mx=q[i][0];if(q[i][1]<my)my=q[i][1];}
  int key[16];for(int i=0;i<k;i++){q[i][0]-=mx;q[i][1]-=my;key[i]=q[i][0]*8+q[i][1];} qsort(key,k,sizeof(int),cmpi);
  int dup=0;for(int s=0;s<no;s++){int kk[16];for(int i=0;i<k;i++)kk[i]=ors[s][i][0]*8+ors[s][i][1];qsort(kk,k,sizeof(int),cmpi);if(!memcmp(kk,key,k*sizeof(int)))dup=1;}
  if(!dup){for(int i=0;i<k;i++){ors[no][i][0]=q[i][0];ors[no][i][1]=q[i][1];}no++;}}
 addcol_init(m*n);
 // rows: to break translation symmetry? keep all
 int rows=0; static int seenrow[200000][8]; 
 for(int o=0;o<no;o++)for(int i=0;i<m;i++)for(int j=0;j<n;j++){int cols[16];int ok=1;for(int t=0;t<k;t++){cols[t]=((i+ors[o][t][0])%m)*n+(j+ors[o][t][1])%n;for(int u=0;u<t;u++)if(cols[u]==cols[t])ok=0;}
   if(!ok)continue; qsort(cols,k,sizeof(int),cmpi); int dup=0; for(int r=0;r<rows&&!dup;r++)if(!memcmp(seenrow[r],cols,k*sizeof(int)))dup=1; if(dup)continue; memcpy(seenrow[rows++],cols,k*sizeof(int)); addrow(cols,k);}
 int res=search(); printf("%d %d %s nodes=%lld\n",m,n,res?"Y":"N",nodes); return 0;}
