/* Compute det(X B - C) at both primes over each split rational prime.
   Stream rational and sqrt(2) coordinates of every coefficient to stdout.
   Input: dimension, then upper triangles of B and C in row-major order
   with one signed decimal pair per entry. Link with Sage's FLINT. */
#include <stdio.h>
#include <stdlib.h>
#include <flint/flint.h>
#include <flint/fmpz.h>
#include <flint/nmod.h>
#include <flint/nmod_mat.h>
#include <flint/nmod_poly.h>
#include <flint/ulong_extras.h>

static int pencil(ulong *out, const fmpz *data, slong n, ulong r, nmod_t mod)
{
    nmod_mat_t B, C, T;
    nmod_poly_t h;
    nmod_mat_init(B,n,n,mod.n);
    nmod_mat_init(C,n,n,mod.n);
    nmod_mat_init(T,n,n,mod.n);
    nmod_poly_init(h,mod.n);
    slong k=0;
    for (int s=0; s<2; ++s) {
        nmod_mat_struct *A=s ? C : B;
        for (slong i=0; i<n; ++i) {
            for (slong j=i; j<n; ++j) {
                ulong a=fmpz_fdiv_ui(data+k++,mod.n);
                ulong b=fmpz_fdiv_ui(data+k++,mod.n);
                nmod_mat_entry(A,j,i)=nmod_mat_entry(A,i,j)=nmod_add(a,nmod_mul(b,r,mod),mod);
            }
        }
    }
    ulong d=nmod_mat_det(B);
    if (d) {
        if (!nmod_mat_solve(T,B,C)) abort();
        nmod_mat_charpoly(h,T);
        if (nmod_poly_degree(h)!=n) abort();
        for (slong j=0; j<=n; ++j)
            out[j]=nmod_mul(d,nmod_poly_get_coeff_ui(h,j),mod);
    }
    nmod_mat_clear(B);
    nmod_mat_clear(C);
    nmod_mat_clear(T);
    nmod_poly_clear(h);
    return d!=0;
}

int main(int argc, char **argv)
{
    slong n;
    if (argc!=3 || sizeof(ulong)!=8 || scanf("%ld",&n)!=1 || n<1 || n>257) return 1;
    ulong p=strtoul(argv[1],NULL,10);
    long count=strtol(argv[2],NULL,10);
    if (p<(1UL<<58) || p>=(1UL<<59) || count<1 || count>20000) return 1;
    slong len=2*n*(n+1);
    fmpz *data=flint_malloc(sizeof(fmpz)*len);
    for (slong i=0; i<len; ++i) {
        fmpz_init(data+i);
        char decimal[4096];
        if (scanf("%4095s",decimal)!=1 || fmpz_set_str(data+i,decimal,10)!=0) return 2;
    }
    ulong pos[258],neg[258];
    while (count>0) {
        do {
            p=n_nextprime(p,1);
            if (p>=(1UL<<59)) return 3;
        } while (p%8!=1 && p%8!=7);
        nmod_t mod;
        nmod_init(&mod,p);
        ulong r=n_sqrtmod(2,p);
        if (nmod_mul(r,r,mod)!=2) return 4;
        if (!pencil(pos,data,n,r,mod) || !pencil(neg,data,n,p-r,mod)) continue;
        ulong inv2=(p+1)/2, inv2r=n_invmod(nmod_add(r,r,mod),p);
        printf("%lu",p);
        for (slong j=0; j<=n; ++j) {
            ulong x=nmod_mul(nmod_add(pos[j],neg[j],mod),inv2,mod);
            ulong y=nmod_mul(nmod_sub(pos[j],neg[j],mod),inv2r,mod);
            ulong t=nmod_mul(r,y,mod);
            if (nmod_add(x,t,mod)!=pos[j] || nmod_sub(x,t,mod)!=neg[j]) return 6;
            printf(" %lu %lu",x,y);
        }
        putchar('\n');
        if (fflush(stdout)!=0) return 5;
        --count;
    }
    for (slong i=0; i<len; ++i) fmpz_clear(data+i);
    flint_free(data);
    flint_cleanup();
    return 0;
}
