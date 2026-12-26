/* Diagnostic for the degree-514 field only. Use PARI 2.17.4's own
 * fincke_pohst with an integral subfield test and a fixed initial bound.
 * This is a timed numerical search, not a proof of completeness. */
#include <pari/pari.h>
#include <pari/paripriv.h>

typedef struct { GEN t, change; } field_state;

/* In either certified portable basis, 1 and sqrt(2) come first. */
static int in_K(GEN x)
{
  long i;
  for (i=3;i<=514;i++) if (signe(gel(x,i))) return 0;
  return 1;
}
static GEN field_init(FP_chk_fun *chk, GEN r, GEN u)
{
  field_state *s=(field_state *)chk->data;
  GEN c=ZM_mul(s->t,u);
  long i,j,k=0;
  /* As in chk_gen_init, move subfield columns to the front in order. */
  for (i=1;i<=514;i++) if (in_K(gel(c,i))) {
    GEN a=gel(r,i), b=gel(u,i), d=gel(c,i);
    k++;
    for (j=i;j>k;j--) {
      gel(r,j)=gel(r,j-1); gel(u,j)=gel(u,j-1); gel(c,j)=gel(c,j-1);
    }
    gel(r,k)=a; gel(u,k)=b; gel(c,k)=d;
  }
  chk->skipfirst=k;
  s->change=c;
  gpwritebin("order.bin",c);
  err_printf("Saved field order, subfield columns %ld\n",k);
  err_flush();
  DEBUGLEVEL_qf=3;
  return divrr(itor(stoi(79751),nbits2prec(576)),utor(25,nbits2prec(576)));
}
static GEN field_check(void *data, GEN x)
{
  field_state *s=(field_state *)data;
  pari_sp top=avma;
  GEN a=ZM_ZC_mul(s->change,x);
  if (in_K(a)) { set_avma(top); return NULL; }
  gpwritebin("candidate.bin",a);
  err_printf("Saved a primitive candidate for exact checking\n");
  err_flush();
  return a;
}
GEN enum514(GEN g, GEN t)
{
  field_state s={t,NULL};
  FP_chk_fun chk={field_check,field_init,NULL,&s,0};
  GEN r,v;
  long debug=DEBUGLEVEL_qf;
  if (typ(g)!=t_MAT || lg(g)!=515 || nbrows(g)!=514 ||
      typ(t)!=t_MAT || lg(t)!=515 || nbrows(t)!=514)
    pari_err_DIM("enum514");
  r=R_from_QR(g,nbits2prec(576));
  if (!r) pari_err_PREC("initial field QR");
  err_printf("Initial field QR returned\n"); err_flush();
  v=fincke_pohst(mkvec(r),NULL,-1,0,&chk);
  DEBUGLEVEL_qf=debug;
  if (!v) pari_err_PREC("field enumeration");
  return v;
}
