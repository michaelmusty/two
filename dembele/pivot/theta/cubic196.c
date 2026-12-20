/* Bounded verification of the cubic relation for every ordered pair.
   Compile without NDEBUG. Use one invocation per uninterrupted packet. */
#ifdef NDEBUG
#error Assertions are part of the certificate.
#endif
#include <assert.h>
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <flint/flint.h>
#include <flint/fmpz.h>
#include <flint/nmod.h>
#include <flint/nmod_mat.h>
#include <flint/ulong_extras.h>
#include <gmp.h>

#define N 257
#define L 1024
#define D (3*(N-1))
#define TR (N*(N+1)/2)
#define LEN (2*(N+1)+4*TR+4*N+4*TR)
#define AT(A,i,j) nmod_mat_entry((A),(i),(j))
typedef struct {
    ulong w[L],pre[L];
} stage;
typedef struct {
    nmod_t mod;
    stage forward,back;
    ulong dual[L],corr;
    int rev[L];
} transform;
static inline ulong add(ulong x,ulong y,ulong p) {
    ulong a=x+y; return a>=p ? a-p : a;
}
static inline ulong sub(ulong x,ulong y,ulong p) {
    return x>=y ? x-y : x+p-y;
}
static inline ulong prod(ulong x,ulong y,nmod_t m) {
    return nmod_mul(x,y,m);
}
static ulong power(ulong x,ulong k,nmod_t m) {
    ulong y=1;
    while (k) {
        if (k&1) y=prod(y,x,m);
        x=prod(x,x,m); k>>=1;
    }
    return y;
}
static void init_stage(stage *s,ulong z,nmod_t m) {
    for (int h=1;h<L;h*=2) {
        ulong a=power(z,L/(2*h),m),v=1;
        for (int j=0;j<h;j++) {
            s->w[h+j]=v;
            s->pre[h+j]=n_mulmod_precomp_shoup(v,m.n);
            v=prod(v,a,m);
        }
    }
}
static void ntt(ulong *a,const transform *t,const stage *s) {
    ulong p=t->mod.n;
    for (int j=0;j<L;j++) {
        int k=t->rev[j];
        if (j<k) { ulong x=a[j]; a[j]=a[k]; a[k]=x; }
    }
    for (int h=1;h<L;h*=2) for (int k=0;k<L;k+=2*h) {
        for (int j=0;j<h;j++) {
            ulong u=a[k+j],v=n_mulmod_shoup(s->w[h+j],a[k+h+j],s->pre[h+j],p);
            a[k+j]=add(u,v,p);
            a[k+j+h]=sub(u,v,p);
        }
    }
}
static void setup(transform *t,const ulong *f,nmod_t m) {
    ulong p=m.n,z=1;
    for (ulong a=2;a<p;a++) {
        z=power(a,(p-1)/L,m);
        if (power(z,L/2,m)==p-1) break;
    }
    assert(power(z,L/2,m)==p-1 && power(z,L,m)==1);
    t->mod=m;
    init_stage(&t->forward,z,m);
    init_stage(&t->back,n_invmod(z,p),m);
    t->rev[0]=0;
    for (int j=1;j<L;j++) t->rev[j]=t->rev[j/2]/2+(j%2)*(L/2);
    /* rev(f)^(-1) through degree 768, evaluated at inverse roots. */
    ulong inv[D+1];
    inv[0]=1;
    for (int j=1;j<=D;j++) {
        ulong a=0;
        for (int k=1;k<=N && k<=j;k++)
            a=sub(a,prod(f[N-k],inv[j-k],m),p);
        inv[j]=a;
    }
    t->corr=inv[D];
    ulong scale=n_invmod(L,p);
    memset(t->dual,0,sizeof(t->dual));
    for (int j=0;j<=D;j++) t->dual[j]=prod(scale,inv[j],m);
    ntt(t->dual,t,&t->back);
}
static void evaluate(ulong *a,const transform *t) {
    memset(a+N,0,(L-N)*sizeof(ulong));
    a[L]=a[0];
    ntt(a,t,&t->forward);
}
/* a contains h on the 1024 roots of unity, then h(0). Output entry k
   is [X^256](X^k h mod f). The single alias is at X^(-768)=X^256. */
static void moments(ulong *out,ulong *a,const transform *t) {
    for (int k=0;k<L;k++) a[k]=prod(a[k],t->dual[k],t->mod);
    ntt(a,t,&t->back);
    for (int k=0;k<N;k++) out[k]=a[N-1-k];
    out[0]=sub(out[0],prod(a[L],t->corr,t->mod),t->mod.n);
}
static void control(const transform *t,const ulong *f) {
    /* Compare the transform with successive multiplication by X. */
    ulong h[L+1]={0},v[N]={0},b[N],p=t->mod.n;
    for (int k=0;k<=D;k++) h[k]=power(k+13,19,t->mod);
    for (int k=D;k>=0;k--) {
        ulong a=v[N-1];
        for (int i=N-1;i>=0;i--)
            v[i]=sub(i?v[i-1]:h[k],prod(f[i],a,t->mod),p);
    }
    h[L]=h[0]; ntt(h,t,&t->forward);
    moments(b,h,t);
    for (int k=0;k<N;k++) {
        ulong a=v[N-1];
        assert(a==b[k]);
        for (int i=N-1;i>=0;i--)
            v[i]=sub(i?v[i-1]:0,prod(f[i],a,t->mod),p);
    }
}
/* P=G(X)^t T G(Y), a=G(X)^t c in the polynomial basis,
   where G=adj(XI-4B^-1 C)e0. Test P^3 against the outer product
   of f'^2 a, allowing a difference supported on the diagonal. */
static int relation(const nmod_mat_t P,const ulong *a,const ulong *f,const transform *t) {
    nmod_t m=t->mod;
    ulong x[L+1],y[L+1],b[N],row[N];
    for (int j=0;j<N;j++) {
        x[j]=a[j];
        y[j]=prod(j+1,f[j+1],m);
    }
    evaluate(x,t); evaluate(y,t);
    for (int j=0;j<=L;j++) x[j]=prod(x[j],prod(y[j],y[j],m),m);
    moments(b,x,t);
    ulong *mid=flint_malloc((L+1)*N*sizeof(ulong));
    ulong *H=flint_malloc(N*N*sizeof(ulong));
    for (int i=0;i<N;i++) {
        for (int j=0;j<N;j++) x[j]=AT(P,i,j);
        evaluate(x,t);
        for (int j=0;j<=L;j++) mid[j*N+i]=x[j];
    }
    for (int i=0;i<=L;i++) {
        memcpy(x,mid+i*N,N*sizeof(ulong));
        evaluate(x,t);
        for (int j=0;j<=L;j++) x[j]=prod(x[j],prod(x[j],x[j],m),m);
        moments(mid+i*N,x,t);
    }
    for (int j=0;j<N;j++) {
        for (int i=0;i<=L;i++) x[i]=mid[i*N+j];
        moments(row,x,t);
        for (int i=0;i<N;i++) H[j*N+i]=sub(row[i],prod(b[i],b[j],m),m.n);
    }
    flint_free(mid);
    int ok=1;
    /* Each entry tests a coefficient of the nondegenerate tensor
       pairing with (X-Y)(P^3-b(X)b(Y)). */
    for (int i=0;i<N;i++) for (int j=0;j<N;j++) {
        ulong u=0,v=0;
        if (i<N-1) u=H[(i+1)*N+j];
        else for (int k=0;k<N;k++) u=sub(u,prod(f[k],H[k*N+j],m),m.n);
        if (j<N-1) v=H[i*N+j+1];
        else for (int k=0;k<N;k++) v=sub(v,prod(f[k],H[i*N+k],m),m.n);
        if (u!=v) ok=0;
    }
    flint_free(H);
    return ok;
}
static inline ulong quadratic(const ulong *a,ulong r,nmod_t m) {
    return add(a[0],prod(r,a[1],m),m.n);
}
static inline ulong quartic(const ulong *a,ulong r,ulong z,nmod_t m) {
    return add(quadratic(a,r,m),prod(z,quadratic(a+2,r,m),m),m.n);
}
static void embedding(const ulong *data,ulong r,ulong z,nmod_t m,int test) {
    ulong p=m.n;
    assert(prod(r,r,m)==2 && add(prod(z,z,m),z,p)==p-1);
    ulong f[N+1],a[N],c[N],v[N],w[N];
    nmod_mat_t B,C,F,G,S,T,Q;
    nmod_mat_init(B,N,N,p); nmod_mat_init(C,N,N,p); nmod_mat_init(F,N,N,p);
    nmod_mat_init(G,N,N,p); nmod_mat_init(S,N,N,p); nmod_mat_init(T,N,N,p);
    nmod_mat_init(Q,N,N,p);
    for (int j=0;j<=N;j++,data+=2) f[j]=quadratic(data,r,m);
    assert(f[N]==1);
    for (int d=0;d<2;d++) {
        nmod_mat_struct *A=d?C:B;
        for (int i=0;i<N;i++) for (int j=i;j<N;j++,data+=2) {
            ulong u=quadratic(data,r,m);
            AT(A,i,j)=AT(A,j,i)=d?prod(4,u,m):u;
        }
    }
    assert(nmod_mat_solve(F,B,C));
    memset(v,0,sizeof(v)); v[0]=1;
    for (int j=N-1;j>=0;j--) {
        for (int k=0;k<N;k++) AT(G,j,k)=v[k];
        nmod_mat_mul_nmod_vec(w,F,v,N);
        memcpy(v,w,sizeof(v));
        v[0]=add(v[0],f[j],p);
    }
    for (int k=0;k<N;k++) assert(v[k]==0);
    assert(nmod_mat_det(G)!=0);
    nmod_mat_transpose(S,G);
    transform t;
    setup(&t,f,m);
    if (test) control(&t,f);
    for (int k=0;k<2;k++,z=p-1-z) {
        assert(add(prod(z,z,m),z,p)==p-1);
        const ulong *q=data;
        for (int j=0;j<N;j++,q+=4) c[j]=quartic(q,r,z,m);
        nmod_mat_mul_nmod_vec(a,G,c,N);
        for (int i=0;i<N;i++) for (int j=i;j<N;j++,q+=4)
            AT(T,i,j)=AT(T,j,i)=quartic(q,r,z,m);
        assert(q-data==4*(N+TR));
        nmod_mat_mul(B,G,T);
        nmod_mat_mul(Q,B,S);
        assert(relation(Q,a,f,&t));
        if (test && k==0) {
            a[0]=add(a[0],1,p);
            assert(!relation(Q,a,f,&t));
            a[0]=sub(a[0],1,p);
            AT(Q,0,0)=add(AT(Q,0,0),1,p);
            assert(!relation(Q,a,f,&t));
        }
    }
    nmod_mat_clear(B); nmod_mat_clear(C); nmod_mat_clear(F);
    nmod_mat_clear(G); nmod_mat_clear(S); nmod_mat_clear(T); nmod_mat_clear(Q);
}
static fmpz *load(void) {
    fmpz *all=flint_malloc(LEN*sizeof(fmpz));
    mpz_t v;
    mpz_init(v);
    for (int i=0;i<LEN;i++) {
        int32_t len;
        unsigned char row[16000];
        assert(fread(&len,4,1,stdin)==1 && len>=-16000 && len<=16000);
        int k=len<0?-len:len;
        assert(fread(row,1,k,stdin)==(size_t)k);
        mpz_import(v,k,-1,1,0,0,row);
        if (len<0) mpz_neg(v,v);
        fmpz_init(all+i);
        fmpz_set_mpz(all+i,v);
    }
    mpz_clear(v);
    assert(getc(stdin)==EOF && !ferror(stdin));
    return all;
}
int main(int argc,char **argv) {
    uint32_t one=1;
    assert(sizeof(ulong)==8 && *(unsigned char *)&one==1 && argc>1);
    fmpz *all=load();
    ulong *data=flint_malloc(sizeof(ulong)*LEN);
    for (int i=1;i<argc;i++) {
        ulong p=strtoul(argv[i],NULL,10);
        assert(p>(1UL<<60) && p<(1UL<<61) && p%3072==1 && n_is_prime(p));
        for (int j=0;j<LEN;j++) data[j]=fmpz_fdiv_ui(all+j,p);
        nmod_t m;
        nmod_init(&m,p);
        ulong r=n_sqrtmod(2,p),d=n_sqrtmod(p-3,p);
        assert(r && d && r<p && d<p);
        ulong z=prod(d-1,(p+1)/2,m);
        embedding(data,r,z,m,i==1);
        embedding(data,p-r,z,m,0);
        printf("%lu\n",p);
        assert(!fflush(stdout));
    }
    for (int i=0;i<LEN;i++) fmpz_clear(all+i);
    flint_free(all); flint_free(data); flint_cleanup();
    return 0;
}
