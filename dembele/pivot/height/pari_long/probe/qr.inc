/* Included in the private PARI 2.17.4 bibli1.c after QR_init.
 * Apply PARI's existing Householder reflectors to independent columns.
 * Only the parent constructs and publishes reflectors, in column order.
 * GPL-2.0-or-later, like PARI. */
#include <pthread.h>
#include <time.h>

#define P8_WORKERS 8
#define P8_MIB ((size_t)1 << 20)

void
p8event(const char *phase, long n, long a, long b)
{
  if (!getenv("PARI8_PROGRESS")) return;
  err_printf("P8 %ld %s n=%ld a=%ld b=%ld stack=%lu\n",
             (long)time(NULL), phase, n, a, b,
             (ulong)(pari_mainstack->top-avma));
  err_flush();
}

struct p8pool;
struct p8worker {
  struct p8pool *pool;
  struct pari_thread thread;
  pthread_t id;
  long first;
  GEN result;
};
struct p8pool {
  pthread_mutex_t mutex;
  pthread_cond_t changed;
  struct p8worker workers[P8_WORKERS];
  long n, prec, count, allocated, started, published;
  int stop, failed;
  GEN input, Q;
};

static void
p8cancel(struct p8pool *p, int failed)
{
  pthread_mutex_lock(&p->mutex);
  p->stop = 1;
  if (failed) p->failed = 1;
  pthread_cond_broadcast(&p->changed);
  pthread_mutex_unlock(&p->mutex);
}

/* The input and each published Q[i] are immutable on the parent stack.
 * Never hold a lock across PARI calls. A worker owns its result until
 * the parent has copied it and published the next reflector. */
static void
p8columns(struct p8worker *w)
{
  struct p8pool *p = w->pool;
  pari_sp top = avma;
  long i, j, ready = 0;
  for (j = w->first; j <= p->n; j += p->count)
  {
    GEN r = RgC_gtofp(gel(p->input,j), p->prec);
    for (i = 1; i < j; i++)
    {
      if (i > ready)
      {
        pthread_mutex_lock(&p->mutex);
        while (!p->stop && i > p->published)
          pthread_cond_wait(&p->changed, &p->mutex);
        ready = p->stop ? -1 : p->published;
        pthread_mutex_unlock(&p->mutex);
        if (ready < 0) return;
      }
      ApplyQ(gel(p->Q,i), r);
      /* Discard the prefix of temporary arithmetic before it fills
       * this worker's fixed stack. No arithmetic or rounding here. */
      if (avma < stack_lim(top, 1))
      {
        pari_sp keep = avma;
        GEN copy = gcopy(r);
        r = gerepile(top, keep, copy);
      }
    }
    pthread_mutex_lock(&p->mutex);
    w->result = r;
    pthread_cond_broadcast(&p->changed);
    while (!p->stop && w->result)
      pthread_cond_wait(&p->changed, &p->mutex);
    ready = p->stop ? -1 : p->published;
    pthread_mutex_unlock(&p->mutex);
    if (ready < 0) return;
    set_avma(top);
  }
}

static void *
p8worker_main(void *arg)
{
  struct p8worker *w = (struct p8worker *)arg;
  pari_thread_start(&w->thread);
  pari_CATCH(CATCH_ALL) { p8cancel(w->pool, 1); }
  pari_TRY { p8columns(w); }
  pari_ENDCATCH;
  pari_thread_close();
  return NULL;
}

static void
p8close(struct p8pool *p)
{
  long i;
  p8cancel(p, 0);
  for (i = 0; i < p->started; i++) pthread_join(p->workers[i].id, NULL);
  for (i = 0; i < p->allocated; i++) pari_thread_free(&p->workers[i].thread);
  pthread_cond_destroy(&p->changed);
  pthread_mutex_destroy(&p->mutex);
  pari_free(p);
}

static int
p8factor(struct p8pool *p, GEN *pB, GEN *pQ, GEN *pL, size_t bytes)
{
  long j, n = p->n;
  time_t last = time(NULL);
  GEN B = cgetg(n+1,t_VEC), L = zeromatcopy(n,n);
  p->Q = cgetg(n,t_VEC);
  for (j = 0; j < p->count; j++)
  {
    struct p8worker *w = &p->workers[j];
    w->pool = p;
    w->first = j+1;
    pari_thread_alloc(&w->thread, bytes, NULL);
    p->allocated++;
    if (pthread_create(&w->id, NULL, p8worker_main, w))
      pari_err(e_MISC,"QR thread creation failed");
    p->started++;
  }
  for (j = 1; j <= n; j++)
  {
    struct p8worker *w = &p->workers[(j-1) % p->count];
    GEN r;
    pthread_mutex_lock(&p->mutex);
    while (!w->result && !p->failed)
      pthread_cond_wait(&p->changed, &p->mutex);
    r = p->failed ? NULL : w->result;
    pthread_mutex_unlock(&p->mutex);
    if (!r) pari_err(e_MISC,"PARI QR worker failed");
    r = gcopy(r);
    if (!p8FindApplyQ(r, L, B, j, p->Q, p->prec)) return 0;
    pthread_mutex_lock(&p->mutex);
    w->result = NULL;
    p->published = j;
    pthread_cond_broadcast(&p->changed);
    pthread_mutex_unlock(&p->mutex);
    if (n >= 128 && (!(j%32) || j == n || time(NULL) - last >= 120))
    {
      p8event("qr-column",n,j,prec2nbits(p->prec));
      last = time(NULL);
    }
  }
  *pB = B; *pQ = p->Q; *pL = L;
  return 1;
}

/* Test only. GMP affir sets just the exponent word for a real zero.
 * Require identical precision, sign and exponent even then. Never
 * compare the unwritten mantissa of a zero. */
static int
p8same(GEN x, GEN y)
{
  long i;
  if (typ(x) != typ(y) || lg(x) != lg(y)) return 0;
  switch (typ(x))
  {
    case t_VEC: case t_COL: case t_MAT:
      for (i=1; i<lg(x); ++i) if (!p8same(gel(x,i),gel(y,i))) return 0;
      return 1;
    case t_REAL:
      if (!signe(x) || !signe(y)) return x[1] == y[1];
      break;
  }
  return gidentical(x,y);
}

/* Only used by the two LLL calls that normally first convert the
 * entire integer matrix. The reference QR_init stays available. */
int
p8qr(GEN m, GEN *B, GEN *Q, GEN *L, long prec)
{
  long n = lg(m)-1, bits = prec2nbits(prec);
  const char *setting = getenv("PARI8_QR");
  long count = setting ? atol(setting) : 0;
  int check = getenv("PARI8_QR_CHECK") != NULL;
  size_t bytes = 16*P8_MIB + 12*(size_t)n*((bits+63)/64+4)*sizeof(long);
  struct p8pool *p;
  volatile int success = 0;

  if (count > P8_WORKERS) pari_err(e_MISC,"too many QR workers");
  if (count > n) count = n;
  while (count > 0 && count*bytes > 1536*P8_MIB) count--;
  if (n != nbrows(m) || (!check && n < 128) || count <= 0)
    return QR_init(RgM_gtofp(m,prec), B,Q,L,prec);

  p8event("qr-begin", n, bits, count);
  p = (struct p8pool *)pari_calloc(sizeof(*p));
  pthread_mutex_init(&p->mutex, NULL);
  pthread_cond_init(&p->changed, NULL);
  p->input = m; p->n = n; p->prec = prec; p->count = count;
  pari_CATCH(CATCH_ALL) {
    GEN err = pari_err_last();
    p8close(p);
    pari_err(0,err);
  }
  pari_TRY { success = p8factor(p, B, Q, L, bytes); }
  pari_ENDCATCH;
  p8close(p);
  p8event("qr-end", n, bits, success);
  if (check)
  {
    pari_sp av = avma;
    GEN b, q, l;
    int ok = QR_init(RgM_gtofp(m,prec), &b,&q,&l,prec);
    if (ok != success || (ok && (!p8same(b,*B) || !p8same(q,*Q)
                                 || !p8same(l,*L))))
      pari_err(e_MISC,"QR comparison failed");
    set_avma(av);
    p8event("qr-checked",n,bits,success);
  }
  return success;
}
