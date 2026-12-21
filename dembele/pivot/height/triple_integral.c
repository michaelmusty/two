/* Check the norm gcd for every triple of the 1,044 D193 images.
   Inputs from triple_forms.gp use coordinates over Z[sqrt(2)]. */
#ifdef NDEBUG
#error The tests require assertions.
#endif
#include <assert.h>
#include <gmp.h>
#include <stdio.h>
#include <stdlib.h>

#define N 1044
#define H 207
typedef struct { mpz_t x,y; } elt;
static elt forms[H][N];
static mpz_t sample[H/3];

static void create(elt *a) { mpz_inits(a->x,a->y,NULL); }
static void release(elt *a) { mpz_clears(a->x,a->y,NULL); }
/* Compute ad-bc in Z[sqrt(2)]. */
static void minor(elt *r,const elt *a,const elt *b,const elt *c,const elt *d) {
    mpz_mul(r->x,a->y,d->y); mpz_submul(r->x,b->y,c->y);
    mpz_mul_ui(r->x,r->x,2);
    mpz_addmul(r->x,a->x,d->x); mpz_submul(r->x,b->x,c->x);
    mpz_mul(r->y,a->x,d->y); mpz_addmul(r->y,a->y,d->x);
    mpz_submul(r->y,b->x,c->y); mpz_submul(r->y,b->y,c->x);
}
/* Determinant by expansion along column k, then absolute norm. */
static void norm(mpz_t u,elt *r,const elt *cof,int l,int k) {
    mpz_set_ui(r->x,0); mpz_set_ui(r->y,0);
    for (int h=l;h<l+3;h++) mpz_addmul(r->x,cof[h].y,forms[h][k].y);
    mpz_mul_ui(r->x,r->x,2);
    for (int h=l;h<l+3;h++) {
        mpz_addmul(r->x,cof[h].x,forms[h][k].x);
        mpz_addmul(r->y,cof[h].x,forms[h][k].y);
        mpz_addmul(r->y,cof[h].y,forms[h][k].x);
    }
    mpz_mul(u,r->y,r->y); mpz_mul_ui(u,u,2);
    mpz_submul(u,r->x,r->x); mpz_abs(u,u);
}
static void read_forms(void) {
    for (int i=0;i<N;i++) for (int h=0;h<H;h++) {
        elt *a=&forms[h][i];
        create(a);
        assert(mpz_inp_str(a->x,stdin,10)>0 && mpz_inp_str(a->y,stdin,10)>0);
    }
    for (int t=0;t<H/3;t++) {
        mpz_init(sample[t]);
        assert(mpz_inp_str(sample[t],stdin,10)>0);
    }
    char c;
    assert(scanf(" %c",&c)==EOF && !ferror(stdin));
}
int main(void) {
    read_forms();
    long total=0,bad=0,dependent=0;
    #pragma omp parallel reduction(+:total,bad,dependent)
    {
        mpz_t g,u;
        mpz_inits(g,u,NULL);
        elt cof[H],r;
        create(&r);
        for (int h=0;h<H;h++) create(&cof[h]);
        #pragma omp for schedule(dynamic,1)
        for (int i=0;i<N;i++) for (int j=i+1;j<N;j++) {
            int ready=0;
            for (int k=j+1;k<N;k++) {
                mpz_set_ui(g,0);
                for (int l=0;l<H;l+=3) {
                    if (l==ready) {
                        for (int t=0;t<3;t++) {
                            int a=l+(t+1)%3,b=l+(t+2)%3;
                            minor(&cof[l+t],&forms[a][i],&forms[a][j],&forms[b][i],&forms[b][j]);
                        }
                        ready+=3;
                    }
                    norm(u,&r,cof,l,k);
                    /* The first triple has an independent PARI determinant
                       for each group, including those after gcd reaches 1. */
                    if (i==0 && j==1 && k==2) assert(mpz_cmp(sample[l/3],u)==0);
                    mpz_gcd(g,g,u);
                    if (k!=2 && mpz_cmp_ui(g,1)==0) break;
                }
                total++;
                if (mpz_cmp_ui(g,1)) {
                    if (mpz_sgn(g)==0 && ((i==4 && ((j==8 && k==707) || (j==13 && k==710)
                            || (j==34 && k==723))) || (i==8 && j==10 && k==362))) {
                        dependent++;
                    } else {
                        if (++bad<=10) gmp_printf("Check triple %d %d %d gcd %Zd\n",i+1,j+1,k+1,g);
                    }
                }
            }
        }
        for (int h=0;h<H;h++) release(&cof[h]);
        release(&r);
        mpz_clears(g,u,NULL);
    }
    printf("All 69 PARI determinant norms for the first triple agree\n");
    printf("Norm gcd one for %ld of %ld triples, dependent %ld, unresolved %ld\n",
           total-dependent-bad,total,dependent,bad);
    assert(total==(long)N*(N-1)*(N-2)/6 && dependent==4 && !bad);
    for (int t=0;t<H/3;t++) mpz_clear(sample[t]);
    for (int i=0;i<N;i++) for (int h=0;h<H;h++) release(&forms[h][i]);
    return 0;
}
