/* Second calculation. Reduce the proposed integer coordinates and check
   Res(f,f') and its multiple by the leading coefficient of (f')^-1 mod f.
   The prime range is disjoint from that used for reconstruction. */
#include <flint/flint.h>
#include <flint/fmpz.h>
#include <flint/nmod_poly.h>
#include <flint/ulong_extras.h>
#include <stdio.h>
#include <stdlib.h>

#define N 257
#define W (2*(N+1)+4)
static void check(const ulong *row, ulong p, ulong r)
{
    nmod_poly_t f,g,b;
    nmod_poly_init(f,p);
    nmod_poly_init(g,p);
    nmod_poly_init(b,p);
    ulong z[N+3];
    for (int j=0; j<N+3; ++j)
        z[j]=(ulong)((row[2*j]+(__uint128_t)row[2*j+1]*r)%p);
    for (int j=0; j<=N; ++j) nmod_poly_set_coeff_ui(f,j,z[j]);
    nmod_poly_derivative(g,f);
    ulong d=nmod_poly_resultant(f,g);
    if (!d || d!=z[N+1] || !nmod_poly_invmod(b,g,f) ||
        (__uint128_t)d*nmod_poly_get_coeff_ui(b,N-1)%p!=z[N+2]) {
        fprintf(stderr,"Verification failed at %lu, root %lu\n",p,r);
        exit(6);
    }
    nmod_poly_clear(f);
    nmod_poly_clear(g);
    nmod_poly_clear(b);
}

int main(int argc, char **argv)
{
    if (argc!=3 || sizeof(ulong)!=8) return 1;
    ulong lo=strtoul(argv[1],NULL,10);
    slong count=strtol(argv[2],NULL,10);
    if (lo<(1UL<<59) || lo>=(1UL<<60) || count<1 || count>8192) return 2;
    ulong p=lo, *moduli=flint_malloc(sizeof(ulong)*count);
    for (slong i=0; i<count; i++) {
        do { p=n_nextprime(p,1); } while (p%8!=1 && p%8!=7);
        if (p>=(1UL<<60)) return 3;
        moduli[i]=p;
    }
    fmpz_comb_t comb;
    fmpz_comb_temp_t temp;
    fmpz_comb_init(comb,moduli,count);
    fmpz_comb_temp_init(temp,comb);
    fmpz_t z;
    fmpz_init(z);
    ulong *table=flint_malloc(sizeof(ulong)*count*W);
    ulong *a=flint_malloc(sizeof(ulong)*count);
    for (int j=0; j<W; ++j) {
        if (!fmpz_inp_raw(z,stdin)) return 4;
        fmpz_multi_mod_ui(a,z,comb,temp);
        for (slong i=0; i<count; i++) table[W*i+j]=a[i];
    }
    if (getc(stdin)!=EOF) return 5;
    fmpz_clear(z);
    fmpz_comb_temp_clear(temp);
    fmpz_comb_clear(comb);
    for (slong i=0; i<count; i++) {
        p=moduli[i];
        ulong r=n_sqrtmod(2,p);
        if (r>=p || (ulong)((__uint128_t)r*r%p)!=2) return 7;
        check(table+W*i,p,r);
        check(table+W*i,p,p-r);
        printf("%lu\n",p);
    }
    flint_free(table);
    flint_free(a);
    flint_free(moduli);
    flint_cleanup();
    return 0;
}
