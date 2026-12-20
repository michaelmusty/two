/* Compute the two lowest principal subresultants of a monic polynomial
   and its derivative at both embeddings of Z[sqrt(2)] into F_p.
   Each output row contains p, then two pairs of ordinary residue coordinates.
   A degree drop greater than one omits the whole prime. */
#include <stdlib.h>
#include <stdio.h>
#include <flint/flint.h>
#include <flint/fmpz.h>
#include <flint/nmod.h>
#include <flint/ulong_extras.h>

#define N 257
#define WIDTH (2*(N+1))

static int principal(ulong *out, const ulong *coords, slong n, ulong r, nmod_t m)
{
    ulong f[N+1], g[N+1], product=1;
    for (slong j=0; j<=n; j++) {
        f[j]=nmod_addmul(coords[2*j],coords[2*j+1],r,m);
        if (j) g[j-1]=nmod_mul(j,f[j],m);
    }
    if (f[n]!=1) abort();
    ulong *a=f, *b=g;
    for (slong k=n-1; k>=1; --k) {
        /* a has degree k+1, b has degree k. Divide by the linear
           quotient u*X+v and keep the remainder in a[0..k-1]. */
        if (b[k]==0) return 0;
        if (k==1) out[1]=nmod_mul(product,b[1],m);
        product=nmod_mul(product,nmod_mul(b[k],b[k],m),m);
        ulong inv=n_invmod(b[k],m.n);
        ulong u=nmod_mul(a[k+1],inv,m);
        ulong v=nmod_mul(nmod_sub(a[k],nmod_mul(u,b[k-1],m),m),inv,m);
        ulong U=n_mulmod_precomp_shoup(u,m.n), V=n_mulmod_precomp_shoup(v,m.n);
        a[0]=nmod_sub(a[0],nmod_mul(v,b[0],m),m);
        for (slong j=1; j<k; ++j) {
            ulong x=n_mulmod_shoup(u,b[j-1],U,m.n);
            ulong y=n_mulmod_shoup(v,b[j],V,m.n);
            a[j]=nmod_sub(a[j],nmod_add(x,y,m),m);
        }
        ulong *tmp=a; a=b; b=tmp;
    }
    out[0]=nmod_mul(product,b[0],m);
    return 1;
}

int main(int argc, char **argv)
{
    slong n;
    if (argc!=3 || sizeof(ulong)!=8 || scanf("%ld",&n)!=1 || n<2 || n>N) return 1;
    ulong p=strtoul(argv[1],NULL,10);
    slong count=strtol(argv[2],NULL,10);
    if (p<(1UL<<60) || p>=(1UL<<61) || count<1 || count>8192) return 2;
    ulong *moduli=flint_malloc(sizeof(ulong)*count);
    for (slong i=0; i<count; i++) {
        do { p=n_nextprime(p,1); } while (p%8!=1 && p%8!=7);
        if (p>=(1UL<<61) || !n_is_prime(p)) return 3;
        moduli[i]=p;
    }
    fmpz_comb_t comb;
    fmpz_comb_temp_t tmp;
    fmpz_comb_init(comb,moduli,count);
    fmpz_comb_temp_init(tmp,comb);
    ulong *all=flint_malloc(sizeof(ulong)*count*WIDTH);
    ulong *line=flint_malloc(sizeof(ulong)*count);
    fmpz_t z;
    fmpz_init(z);
    for (slong j=0; j<2*(n+1); ++j) {
        char raw[32768];
        if (scanf("%32767s",raw)!=1 || fmpz_set_str(z,raw,16)!=0) return 4;
        fmpz_multi_mod_ui(line,z,comb,tmp);
        for (slong i=0; i<count; ++i) all[i*WIDTH+j]=line[i];
    }
    fmpz_clear(z);
    fmpz_comb_temp_clear(tmp);
    fmpz_comb_clear(comb);
    for (slong i=0; i<count; ++i) {
        p=moduli[i];
        nmod_t m;
        nmod_init(&m,p);
        ulong r=n_sqrtmod(2,p), x[2],y[2];
        if (r>=p || nmod_mul(r,r,m)!=2) return 5;
        if (!principal(x,all+i*WIDTH,n,r,m) || !principal(y,all+i*WIDTH,n,p-r,m))
            continue;
        ulong half=(p+1)/2, inv=n_invmod(nmod_add(r,r,m),p);
        printf("%lu",p);
        for (int j=0;j<2;j++) {
            ulong a=nmod_mul(nmod_add(x[j],y[j],m),half,m);
            ulong b=nmod_mul(nmod_sub(x[j],y[j],m),inv,m);
            if (nmod_addmul(a,b,r,m)!=x[j] || nmod_addmul(a,b,p-r,m)!=y[j]) abort();
            printf(" %lu %lu",a,b);
        }
        putchar('\n');
    }
    flint_free(line);
    flint_free(all);
    flint_free(moduli);
    flint_cleanup();
    return 0;
}
