/* Verify the D193 polynomial, D196 trace pairing and norm of det(B).
   The input stream comes from relative_pencil.py. */
#ifdef NDEBUG
#error The polynomial and trace tests use assertions.
#endif
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <flint/flint.h>
#include <flint/nmod.h>
#include <flint/nmod_mat.h>
#include <flint/ulong_extras.h>
#include <gmp.h>

#define N 257
#define LEN (2*(N+1)+2*N*(N+1))
#define AT(A,i,j) nmod_mat_entry((A),(i),(j))

static ulong add(ulong a, ulong b, ulong p) {
    ulong x=a+b;
    return x>=p ? x-p : x;
}
static ulong evaluate(const ulong *a, ulong r, nmod_t m) {
    return add(a[0],nmod_mul(r,a[1],m),m.n);
}
static ulong embedding(const ulong *a, ulong r, nmod_t m) {
    ulong p=m.n, f[N+1], v[N]={0}, w[N];
    nmod_mat_t B,C,F,G;
    nmod_mat_init(B,N,N,p); nmod_mat_init(C,N,N,p);
    nmod_mat_init(F,N,N,p); nmod_mat_init(G,N,N,p);
    for(int j=0;j<=N;j++,a+=2) f[j]=evaluate(a,r,m);
    assert(f[N]==1);
    for(int k=0;k<2;k++) {
        nmod_mat_struct *A=k?C:B;
        for(int i=0;i<N;i++) for(int j=i;j<N;j++,a+=2) {
            ulong x=evaluate(a,r,m);
            AT(A,i,j)=AT(A,j,i)=k?nmod_mul(4,x,m):x;
        }
    }
    ulong d=nmod_mat_det(B);
    assert(d && nmod_mat_solve(F,B,C));
    v[0]=1;
    for(int j=N-1;j>=0;j--) {
        /* Coefficients of adj(XI-F)e_1 from high to low. */
        ulong t=0;
        for(int i=0;i<N;i++) {
            AT(G,j,i)=v[i];
            t=add(t,nmod_mul(AT(B,0,i),v[i],m),p);
        }
        assert(t==nmod_mul(j+1,f[j+1],m));
        nmod_mat_mul_nmod_vec(w,F,v,N);
        memcpy(v,w,sizeof(v));
        v[0]=add(v[0],f[j],p);
    }
    for(int i=0;i<N;i++) assert(!v[i]);
    assert(nmod_mat_det(G));
    nmod_mat_clear(B); nmod_mat_clear(C);
    nmod_mat_clear(F); nmod_mat_clear(G);
    return d;
}
static void read_integer(mpz_t z) {
    int32_t size;
    assert(fread(&size,4,1,stdin)==1 && size>=-200000 && size<=200000);
    size_t n=abs(size);
    unsigned char *buf=malloc(n+1);
    assert(buf && fread(buf,1,n,stdin)==n);
    mpz_import(z,n,-1,1,0,0,buf);
    if(size<0) mpz_neg(z,z);
    free(buf);
}
int main(int argc,char **argv) {
    uint32_t one=1;
    assert(sizeof(ulong)==8 && *(unsigned char *)&one==1 && argc==2);
    long count=strtol(argv[1],NULL,10);
    assert(count>0 && count<20000);
    mpz_t *data=malloc((LEN+1)*sizeof(mpz_t));
    for(int i=0;i<=LEN;i++) { mpz_init(data[i]); read_integer(data[i]); }
    assert(getc(stdin)==EOF && !ferror(stdin));
    ulong *primes=malloc(count*sizeof(ulong)), p=1UL<<60;
    for(long i=0;i<count;i++) {
        do p=n_nextprime(p,1); while(p%8!=1 && p%8!=7);
        assert(p<(1UL<<61) && n_is_prime(p));
        primes[i]=p;
    }
    long done=0;
    #pragma omp parallel for schedule(dynamic,1)
    for(long i=0;i<count;i++) {
        nmod_t m;
        nmod_init(&m,primes[i]);
        ulong r=n_sqrtmod(2,m.n);
        assert(nmod_mul(r,r,m)==2);
        ulong *a=malloc(LEN*sizeof(ulong));
        for(int j=0;j<LEN;j++) a[j]=mpz_fdiv_ui(data[j],m.n);
        ulong d=embedding(a,r,m), e=embedding(a,m.n-r,m);
        assert(nmod_mul(d,e,m)==mpz_fdiv_ui(data[LEN],m.n));
        free(a);
        #pragma omp critical
        {
            done++;
            if(done%1024==0 || done==count) {
                printf("Checked %ld of %ld primes\n",done,count);
                fflush(stdout);
            }
        }
    }
    assert(done==count);
    printf("Split primes from %lu through %lu\n",primes[0],primes[count-1]);
    for(int i=0;i<=LEN;i++) mpz_clear(data[i]);
    free(data); free(primes);
    return 0;
}
