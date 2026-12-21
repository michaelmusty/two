/* On the D193 quotient by the first 152 columns, test all triples
   using the two integral lower matrices supplied by triple_gram.gp. */
#ifdef NDEBUG
#error The tests require assertions.
#endif
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 1044
typedef int64_t row[N];
typedef __int128 wide;
static row A[N], B[N], minors[N];

static void read_form(row *G) {
    for (int i=0;i<N;i++) {
        for (int j=0;j<N;j++) {
            long x;
            assert(scanf("%ld",&x)==1 && -8192<=x && x<=8192);
            G[i][j]=x;
            if (j<i) assert(G[i][j]==G[j][i]);
        }
        assert(G[i][i]>0);
    }
}
static int64_t minor(row *G,int i,int j) {
    int64_t x=G[i][i]*G[j][j]-G[i][j]*G[i][j];
    assert(x>0);
    return x;
}
static int64_t det(row *G,int i,int j,int k) {
    int64_t a=G[i][i],b=G[j][j],c=G[k][k],x=G[i][j],y=G[i][k],z=G[j][k];
    return a*b*c + 2*x*y*z - a*z*z - b*y*y - c*x*x;
}
static int64_t smaller(int64_t a,int64_t b) {return a<b?a:b;}
int main(void) {
    read_form(A); read_form(B);
    char extra;
    assert(scanf(" %c",&extra)==EOF && !ferror(stdin));
    for (int i=0;i<N;i++) for (int j=i+1;j<N;j++)
        minors[i][j]=minor(A,i,j)*minor(B,i,j);
    /* The entry bound gives minors <= 2^26 and |det| < 2^42.
       Compare squares with signed 128 bit products throughout. */
    int bound=20000,at[3]={0},dependent=0;
    long total=0;
    for (int i=0;i<N;i++) for (int j=i+1;j<N;j++) for (int k=j+1;k<N;k++) {
        total++;
        int64_t m=smaller(minors[i][j],smaller(minors[i][k],minors[j][k]));
        int64_t a=det(A,i,j,k),b=det(B,i,j,k);
        wide t=(wide)4*a*b;
        if (a<=0 || b<=0 || t<(wide)3190*3190*m) {
            /* These are exactly the relations verified by triple_forms.gp. */
            assert((i==4 && ((j==8 && k==707) || (j==13 && k==710)
                    || (j==34 && k==723))) || (i==8 && j==10 && k==362));
            dependent++;
            continue;
        }
        if (t<(wide)bound*bound*m) {
            while (t<(wide)bound*bound*m) bound--;
            at[0]=i+1; at[1]=j+1; at[2]=k+1;
        }
    }
    printf("Gram tests on %ld triples, dependent %d\n",total,dependent);
    printf("Smallest integer bound among passing triples %d at quotient indices %d %d %d\n",
           bound,at[0],at[1],at[2]);
    assert(total==(long)N*(N-1)*(N-2)/6);
    assert(dependent==4 && bound==3642);
    return 0;
}
