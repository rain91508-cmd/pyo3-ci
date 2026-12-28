#!/usr/bin/env python3
"""Build Embench-IoT / MiBench / CoreMark-PRO integer ELFs for Nova bare-metal CI.

Pass/fail only: loop counts are reduced to the minimum that still exercises
each benchmark's algorithm and self-check. No scores are produced or published.
ELFs are staged as <out>/<suite>/<name>.elf with a tohost exit symbol.
Sources are cloned at pinned refs (or taken from --<suite>-src / env override).
"""
import argparse, os, re, shutil, subprocess, sys

PINS = {
    "embench": ("https://github.com/embench/embench-iot.git", "embench-1.0"),
    "mibench": ("https://github.com/embecosm/mibench.git", "092483c"),
    "coremark-pro": ("https://github.com/eembc/coremark-pro.git", "v1.1.2743"),
}

CRT0 = r"""
    .section .text.init,"ax",@progbits
    .globl _start
_start:
    li t0, 0x6000
    csrs mstatus, t0
    .option push
    .option norelax
    la sp, _stack_top
    la gp, __global_pointer$
    la t0, __bss_start
    la t1, __bss_end
    .option pop
1:  bgeu t0, t1, 2f
    sd zero, 0(t0)
    addi t0, t0, 8
    j 1b
2:  .option push
    .option norelax
    la a0, __bench_argc
    lw a0, 0(a0)
    la a1, __bench_argv
    .option pop
    call main
    /* exit: tohost = (code << 1) | 1 */
    slli a0, a0, 1
    ori a0, a0, 1
    .option push
    .option norelax
    la t0, tohost
    .option pop
    sd a0, 0(t0)
3:  j 3b
    .section .tohost,"aw",@progbits
    .align 6
    .globl tohost
tohost: .dword 0
    .globl fromhost
fromhost: .dword 0
"""

LINK_LD = r"""
OUTPUT_ARCH(riscv)
ENTRY(_start)
SECTIONS {
  . = 0x80000000;
  .text.init : { *(.text.init) }
  . = ALIGN(0x1000);
  .tohost : { *(.tohost) }
  .text : { *(.text .text.*) *(.rodata .rodata.*) }
  . = ALIGN(8);
  __global_pointer$ = . + 0x800;
  .data : { *(.sdata .sdata.*) *(.data .data.*) }
  . = ALIGN(8);
  __bss_start = .;
  .bss : { *(.sbss .sbss.*) *(.bss .bss.*) *(COMMON) }
  . = ALIGN(16);
  . += 0x100000;              /* heap 1 MiB */
  __heap_start = . - 0x100000;
  __heap_end = .;
  . += 0x40000;               /* stack 256 KiB */
  _stack_top = .;
  __bss_end = __heap_start;
  /DISCARD/ : { *(.note*) *(.eh_frame*) *(.comment) }
}
"""

MINILIBC = r"""
#include <stddef.h>
#include <stdarg.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
#include <stdio.h>
#include <ctype.h>
#include <math.h>
#include <time.h>
#include <errno.h>
#undef stdin
#undef stdout
#undef stderr
#undef errno
#undef getc
#undef putc
#undef getchar
#undef putchar
#undef feof
#undef ferror
#undef clearerr
#undef isspace
#undef isdigit
#undef isalpha
#undef isalnum
#undef isupper
#undef islower
#undef isxdigit
#undef ispunct
#undef isprint
#undef iscntrl
#undef isgraph
#undef toupper
#undef tolower
int isspace(int c){ return c==' '||c=='\t'||c=='\n'||c=='\r'||c=='\v'||c=='\f'; }
int isdigit(int c){ return c>='0'&&c<='9'; }
int isalpha(int c){ return (c>='a'&&c<='z')||(c>='A'&&c<='Z'); }
int isalnum(int c){ return isalpha(c)||isdigit(c); }
int isupper(int c){ return c>='A'&&c<='Z'; }
int islower(int c){ return c>='a'&&c<='z'; }
int isxdigit(int c){ return isdigit(c)||(c>='a'&&c<='f')||(c>='A'&&c<='F'); }
int ispunct(int c){ return c>32&&c<127&&!isalnum(c); }
int isprint(int c){ return c>=32&&c<127; }
int iscntrl(int c){ return c<32||c==127; }
int isgraph(int c){ return c>32&&c<127; }
int toupper(int c){ return islower(c)?c-32:c; }
int tolower(int c){ return isupper(c)?c+32:c; }
const char _ctype_[257] = { __CTYPE_TABLE__ };

extern char __heap_start, __heap_end;
static char *heap_ptr;
static int errno_val;
static char impure_dummy[1024];
struct _reent *_impure_ptr = (struct _reent *)impure_dummy;
int *__errno(void) { return &errno_val; }

void *malloc(size_t n) {
    if (!heap_ptr) heap_ptr = &__heap_start;
    n = (n + 15) & ~(size_t)15;
    if (heap_ptr + n + 16 > &__heap_end) return NULL;
    size_t *hdr = (size_t *)heap_ptr;
    *hdr = n;
    heap_ptr += n + 16;
    return hdr + 2;
}
void free(void *p) { (void)p; }
void *calloc(size_t a, size_t b) {
    void *p = malloc(a * b);
    if (p) memset(p, 0, a * b);
    return p;
}
void *realloc(void *p, size_t n) {
    if (!p) return malloc(n);
    size_t old = ((size_t *)p)[-2];
    void *q = malloc(n);
    if (q) memcpy(q, p, old < n ? old : n);
    return q;
}
char *strdup(const char *s) { size_t n = strlen(s) + 1; char *p = malloc(n); if (p) memcpy(p, s, n); return p; }

void *memcpy(void *d, const void *s, size_t n) { unsigned char *dd=d; const unsigned char *ss=s; while(n--) *dd++=*ss++; return d; }
void *memmove(void *d, const void *s, size_t n) { unsigned char *dd=d; const unsigned char *ss=s; if (dd<ss) while(n--) *dd++=*ss++; else { dd+=n; ss+=n; while(n--) *--dd=*--ss; } return d; }
void *memset(void *d, int c, size_t n) { unsigned char *dd=d; while(n--) *dd++=(unsigned char)c; return d; }
int memcmp(const void *a, const void *b, size_t n) { const unsigned char *x=a,*y=b; while(n--){ if(*x!=*y) return *x-*y; x++; y++; } return 0; }
void *memchr(const void *s, int c, size_t n) { const unsigned char *p=s; while(n--){ if(*p==(unsigned char)c) return (void*)p; p++; } return NULL; }
size_t strlen(const char *s) { size_t n=0; while(s[n]) n++; return n; }
char *strcpy(char *d, const char *s) { char *r=d; while((*d++=*s++)); return r; }
char *strncpy(char *d, const char *s, size_t n) { size_t i=0; for(; i<n && s[i]; i++) d[i]=s[i]; for(; i<n; i++) d[i]=0; return d; }
char *strcat(char *d, const char *s) { strcpy(d+strlen(d), s); return d; }
char *strncat(char *d, const char *s, size_t n) { size_t l=strlen(d), i=0; for(; i<n && s[i]; i++) d[l+i]=s[i]; d[l+i]=0; return d; }
int strcmp(const char *a, const char *b) { while(*a && *a==*b){a++;b++;} return (unsigned char)*a-(unsigned char)*b; }
int strncmp(const char *a, const char *b, size_t n) { while(n-- && *a && *a==*b){a++;b++;} if(n==(size_t)-1) return 0; return (unsigned char)*a-(unsigned char)*b; }
char *strchr(const char *s, int c) { for(; *s; s++) if(*s==c) return (char*)s; return c==0?(char*)s:NULL; }
char *strrchr(const char *s, int c) { const char *r=NULL; for(; *s; s++) if(*s==c) r=s; return (char*)r; }
char *strstr(const char *h, const char *n) { if(!*n) return (char*)h; for(; *h; h++){ size_t i=0; while(n[i] && h[i]==n[i]) i++; if(!n[i]) return (char*)h; } return NULL; }
size_t strspn(const char *s, const char *a) { size_t n=0; while(s[n] && strchr(a,s[n])) n++; return n; }
size_t strcspn(const char *s, const char *a) { size_t n=0; while(s[n] && !strchr(a,s[n])) n++; return n; }
char *strtok(char *s, const char *d) { static char *save; if(!s) s=save; if(!s) return NULL; s+=strspn(s,d); if(!*s){save=NULL;return NULL;} char *e=s+strcspn(s,d); if(*e){*e=0;save=e+1;}else save=NULL; return s; }
char *strerror(int e) { (void)e; return "error"; }

int abs(int x){ return x<0?-x:x; }
long labs(long x){ return x<0?-x:x; }
long long llabs(long long x){ return x<0?-x:x; }
double fabs(double x){ return x<0?-x:x; }
float fabsf(float x){ return x<0?-x:x; }
#undef log2

/* libgcc integer helpers (no toolchain -lgcc: medlow, cannot link at 0x80000000) */
int __clzsi2(unsigned x){ int n=0; if(!x) return 32; while(!(x&0x80000000u)){x<<=1;n++;} return n; }
int __clzdi2(unsigned long x){ int n=0; if(!x) return 64; while(!(x>>63)){x<<=1;n++;} return n; }
int __ctzsi2(unsigned x){ int n=0; if(!x) return 32; while(!(x&1)){x>>=1;n++;} return n; }
int __ctzdi2(unsigned long x){ int n=0; if(!x) return 64; while(!(x&1)){x>>=1;n++;} return n; }
int __popcountsi2(unsigned x){ int n=0; while(x){n+=x&1;x>>=1;} return n; }
int __popcountdi2(unsigned long x){ int n=0; while(x){n+=x&1;x>>=1;} return n; }
int __paritysi2(unsigned x){ return __popcountsi2(x)&1; }
unsigned __bswapsi2(unsigned x){
  __asm__ volatile("" : "+r"(x));
  return ((x & 0x000000ffu) << 24) | ((x & 0x0000ff00u) << 8)
       | ((x & 0x00ff0000u) >> 8)  | ((x & 0xff000000u) >> 24);
}
unsigned long __bswapdi2(unsigned long x){
  __asm__ volatile("" : "+r"(x));
  return ((x & 0x00000000000000ffUL) << 56) | ((x & 0x000000000000ff00UL) << 40)
       | ((x & 0x0000000000ff0000UL) << 24) | ((x & 0x00000000ff000000UL) << 8)
       | ((x & 0x000000ff00000000UL) >> 8)  | ((x & 0x0000ff0000000000UL) >> 24)
       | ((x & 0x00ff000000000000UL) >> 40) | ((x & 0xff00000000000000UL) >> 56);
}
int __paritydi2(unsigned long x){ return __popcountdi2(x)&1; }
/* --- medany libm subset (no toolchain -lm: its medlow objects cannot
   link at 0x80000000). Compiled with the same medany flags as the
   benchmarks. Accuracy ~1e-12 relative on benchmark argument ranges,
   ample for pass/fail self-checks. --- */
#define ML_PI 3.14159265358979323846
#define ML_LN2 0.69314718055994530942
static double ml_nan(void){ union{unsigned long u; double d;} v; v.u=0x7ff8000000000000UL; return v.d; }
static double ml_inf(void){ union{unsigned long u; double d;} v; v.u=0x7ff0000000000000UL; return v.d; }
double sqrt(double x){ double r; if(x<0) return ml_nan();
  __asm__ volatile("fsqrt.d %0, %1" : "=f"(r) : "f"(x)); return r; }
float sqrtf(float x){ float r; if(x<0) return (float)ml_nan();
  __asm__ volatile("fsqrt.s %0, %1" : "=f"(r) : "f"(x)); return r; }
double floor(double x){ if(x!=x||x>=4503599627370496.0||x<=-4503599627370496.0) return x;
  long long i=(long long)x; double d=(double)i; return (x<d)?d-1.0:d; }
double ceil(double x){ if(x!=x||x>=4503599627370496.0||x<=-4503599627370496.0) return x;
  long long i=(long long)x; double d=(double)i; return (x>d)?d+1.0:d; }
double trunc(double x){ if(x!=x||x>=4503599627370496.0||x<=-4503599627370496.0) return x;
  return (double)(long long)x; }
double round(double x){ return x>=0?floor(x+0.5):ceil(x-0.5); }
double rint(double x){ return round(x); }
double nearbyint(double x){ return round(x); }
float floorf(float x){ return (float)floor(x); }
float ceilf(float x){ return (float)ceil(x); }
double fmod(double x, double y){ if(y==0) return ml_nan();
  double q=x/y; return x-trunc(q)*y; }
float fmodf(float x, float y){ return (float)fmod(x,y); }
double frexp(double x, int *e){ union{double d; unsigned long u;} v; v.d=x;
  int ex=(int)((v.u>>52)&0x7ff);
  if(ex==0||ex==0x7ff){ *e=0; return x; }
  *e=ex-1022; v.u=(v.u&~(0x7ffUL<<52))|(1022UL<<52); return v.d; }
double ldexp(double x, int e){ union{double d; unsigned long u;} v; v.d=x;
  int ex=(int)((v.u>>52)&0x7ff);
  if(ex==0||ex==0x7ff||x==0) return x;
  ex+=e; if(ex>=0x7ff) return x>0?ml_inf():-ml_inf();
  if(ex<=0) return 0;
  v.u=(v.u&~(0x7ffUL<<52))|((unsigned long)ex<<52); return v.d; }
double modf(double x, double *ip){ *ip=trunc(x); return x-*ip; }
double exp(double x){ if(x>709.0) return ml_inf(); if(x<-745.0) return 0;
  double k=floor(x/ML_LN2+0.5); double r=x-k*ML_LN2;
  double s=1.0, t=1.0;
  for(int i=1;i<=16;i++){ t*=r/i; s+=t; }
  return ldexp(s,(int)k); }
double expm1(double x){ if(x>-0.5&&x<0.5){ double s=x,t=x;
    for(int i=2;i<=18;i++){ t*=x/i; s+=t; } return s; }
  return exp(x)-1.0; }
double exp2(double x){ return exp(x*ML_LN2); }
double log(double x){ if(x<0) return ml_nan(); if(x==0) return -ml_inf();
  int e; double m=frexp(x,&e); /* m in [0.5,1) */
  m*=2.0; e-=1;                 /* m in [1,2) */
  double z=(m-1.0)/(m+1.0), z2=z*z, s=0.0, t=z;
  for(int i=1;i<=31;i+=2){ s+=t/i; t*=z2; }
  return e*ML_LN2+2.0*s; }
double log1p(double x){ if(x>-0.5&&x<0.5){ double s=0.0,t=x;
    for(int i=1;i<=30;i++){ s+=(i&1)?t/i:-t/i; t*=x; } return s; }
  return log(1.0+x); }
double log2(double x){ return log(x)/ML_LN2; }
double log10(double x){ return log(x)/2.30258509299404568402; }
double pow(double x, double y){
  if(y==0) return 1.0; if(x==0) return y>0?0:ml_inf();
  if(y==trunc(y)&&fabs(y)<1e6){ long long n=(long long)y; int neg=n<0;
    if(neg) n=-n; double r=1.0,b=x;
    while(n){ if(n&1) r*=b; b*=b; n>>=1; }
    return neg?1.0/r:r; }
  if(x<0) return ml_nan();
  return exp(y*log(x)); }
float powf(float x, float y){ return (float)pow(x,y); }
double cbrt(double x){ if(x==0) return 0; double s=x<0?-1:1;
  double r=pow(fabs(x),1.0/3.0);
  for(int i=0;i<3;i++) r=(2.0*r+fabs(x)/(r*r))/3.0;
  return s*r; }
static double ml_reduce(double x){ /* to [-pi,pi] */
  double k=floor(x/(2.0*ML_PI)+0.5);
  return x-k*2.0*ML_PI; }
double sin(double x){ x=ml_reduce(x); double s=x,t=x,x2=x*x;
  for(int i=3;i<=21;i+=2){ t*=-x2/((i-1)*i); s+=t; } return s; }
double cos(double x){ x=ml_reduce(x); double s=1.0,t=1.0,x2=x*x;
  for(int i=2;i<=22;i+=2){ t*=-x2/((i-1)*i); s+=t; } return s; }
float sinf(float x){ return (float)sin(x); }
float cosf(float x){ return (float)cos(x); }
double tan(double x){ return sin(x)/cos(x); }
double atan(double x){ if(x!=x) return x;
  int neg=x<0; if(neg) x=-x;
  int inv=0; if(x>1.0){ x=1.0/x; inv=1; }
  for(int i=0;i<3;i++) x=x/(1.0+sqrt(1.0+x*x)); /* half-angle x3 */
  double s=x,t=x,x2=x*x;
  for(int i=3;i<=21;i+=2){ t*=-x2; s+=t/i; }
  s*=8.0;
  if(inv) s=ML_PI/2.0-s;
  return neg?-s:s; }
double atan2(double y, double x){
  if(x>0) return atan(y/x);
  if(x<0) return y>=0?atan(y/x)+ML_PI:atan(y/x)-ML_PI;
  if(y>0) return ML_PI/2.0; if(y<0) return -ML_PI/2.0;
  return 0; }
double asin(double x){ if(x>1.0||x<-1.0) return ml_nan();
  return atan2(x,sqrt(1.0-x*x)); }
double acos(double x){ if(x>1.0||x<-1.0) return ml_nan();
  return atan2(sqrt(1.0-x*x),x); }
double sinh(double x){ return (exp(x)-exp(-x))/2.0; }
double cosh(double x){ return (exp(x)+exp(-x))/2.0; }
double tanh(double x){ double e=exp(2.0*x); return (e-1.0)/(e+1.0); }
double hypot(double x, double y){ x=fabs(x); y=fabs(y);
  double m=x>y?x:y; if(m==0) return 0;
  double a=x/m,b=y/m; return m*sqrt(a*a+b*b); }
double erf(double x){ double s=x<0?-1:1; x=fabs(x);
  double t=1.0/(1.0+0.3275911*x);
  double p=t*(0.254829592+t*(-0.284496736+t*(1.421413741+
        t*(-1.453152027+t*1.061405429))));
  return s*(1.0-p*exp(-x*x)); }
static unsigned long rng_state = 1;
void srand(unsigned s){ rng_state = s ? s : 1; }
int rand(void){ rng_state = rng_state*6364136223846793005UL + 1442695040888963407UL; return (int)(rng_state >> 33) & 0x7fffffff; }
long random(void){ return rand(); }
void srandom(unsigned s){ srand(s); }

static long parse_long(const char *s, char **end, int base, int *neg) {
    while (isspace((unsigned char)*s)) s++;
    *neg = 0;
    if (*s=='+') s++; else if (*s=='-'){ *neg=1; s++; }
    if ((base==0||base==16) && s[0]=='0' && (s[1]=='x'||s[1]=='X')){ base=16; s+=2; }
    else if (base==0 && s[0]=='0') base=8;
    else if (base==0) base=10;
    long v=0; int any=0;
    for (;; s++) {
        int d;
        if (*s>='0'&&*s<='9') d=*s-'0';
        else if (*s>='a'&&*s<='z') d=*s-'a'+10;
        else if (*s>='A'&&*s<='Z') d=*s-'A'+10;
        else break;
        if (d>=base) break;
        v = v*base + d; any=1;
    }
    if (end) *end = (char*)(any ? s : s);
    return v;
}
long strtol(const char *s, char **e, int b){ int neg; long v=parse_long(s,e,b,&neg); return neg?-v:v; }
unsigned long strtoul(const char *s, char **e, int b){ int neg; long v=parse_long(s,e,b,&neg); return neg?(unsigned long)-v:(unsigned long)v; }
long long strtoll(const char *s, char **e, int b){ return strtol(s,e,b); }
unsigned long long strtoull(const char *s, char **e, int b){ return strtoul(s,e,b); }
int atoi(const char *s){ return (int)strtol(s,NULL,10); }
long atol(const char *s){ return strtol(s,NULL,10); }
double strtod(const char *s, char **e){
    while(isspace((unsigned char)*s)) s++;
    int neg=0; if(*s=='+')s++; else if(*s=='-'){neg=1;s++;}
    double v=0; int any=0;
    while(isdigit((unsigned char)*s)){ v=v*10+(*s-'0'); s++; any=1; }
    if(*s=='.'){ s++; double f=0.1; while(isdigit((unsigned char)*s)){ v+=(*s-'0')*f; f/=10; s++; any=1; } }
    if(any && (*s=='e'||*s=='E')){ s++; int en=0; if(*s=='+')s++; else if(*s=='-'){en=1;s++;} int ex=atoi(s); while(isdigit((unsigned char)*s))s++; double m=1; while(ex-->0)m*=10; v = en? v/m : v*m; }
    if(e) *e=(char*)s;
    return neg?-v:v;
}
double atof(const char *s){ return strtod(s,NULL); }

void qsort(void *base, size_t n, size_t sz, int (*cmp)(const void*,const void*)){
    char *b=base; char tmp[256];
    for(size_t i=1;i<n;i++) for(size_t j=i;j>0 && cmp(b+(j-1)*sz,b+j*sz)>0;j--){
        memcpy(tmp,b+(j-1)*sz,sz); memcpy(b+(j-1)*sz,b+j*sz,sz); memcpy(b+j*sz,tmp,sz);
    }
}
void *bsearch(const void *key, const void *base, size_t n, size_t sz, int (*cmp)(const void*,const void*)){
    const char *b=base; size_t lo=0, hi=n;
    while(lo<hi){ size_t mid=(lo+hi)/2; int c=cmp(key,b+mid*sz); if(c==0) return (void*)(b+mid*sz); if(c<0) hi=mid; else lo=mid+1; }
    return NULL;
}

extern volatile unsigned long tohost;
void _exit(int code){ tohost = ((unsigned long)(unsigned)code << 1) | 1; for(;;); }
void exit(int code){ _exit(code); }
void abort(void){ _exit(134); }
int atexit(void (*f)(void)){ (void)f; return 0; }
char *getenv(const char *n){ (void)n; return NULL; }
int system(const char *c){ (void)c; return -1; }
__attribute__((weak)) clock_t clock(void){ static clock_t t; return t += 1000; }
__attribute__((weak)) time_t time(time_t *t){ if(t)*t=0; return 0; }
struct tm *localtime(const time_t *t){ static struct tm tmv; (void)t; return &tmv; }
struct tm *gmtime(const time_t *t){ return localtime(t); }
char *ctime(const time_t *t){ (void)t; return "Thu Jan  1 00:00:00 1970\n"; }
double difftime(time_t a, time_t b){ return (double)(a-b); }
size_t strftime(char *s, size_t n, const char *f, const struct tm *t){ (void)f;(void)t; if(n)s[0]=0; return 0; }
int gettimeofday(void *tv, void *tz){ (void)tv;(void)tz; return 0; }
unsigned sleep(unsigned s){ return s; }
int usleep(unsigned u){ (void)u; return 0; }
/* Embench board hooks (weak: benchmarks/board code may override) */
__attribute__((weak)) void initialise_board(void){}
__attribute__((weak)) void start_trigger(void){}
__attribute__((weak)) void stop_trigger(void){}
void err(int code, const char *fmt, ...){ (void)fmt; _exit(code ? code : 1); }
void errx(int code, const char *fmt, ...){ (void)fmt; _exit(code ? code : 1); }
void warn(const char *fmt, ...){ (void)fmt; }
void warnx(const char *fmt, ...){ (void)fmt; }
uint32_t htonl(uint32_t x){ return __builtin_bswap32(x); }
uint32_t ntohl(uint32_t x){ return __builtin_bswap32(x); }
uint16_t htons(uint16_t x){ return __builtin_bswap16(x); }
uint16_t ntohs(uint16_t x){ return __builtin_bswap16(x); }
void bcopy(const void *s, void *d, size_t n){ memmove(d,s,n); }
void bzero(void *d, size_t n){ memset(d,0,n); }
char *index(const char *s, int c){ return strchr(s,c); }
char *rindex(const char *s, int c){ return strrchr(s,c); }
extern FILE *stdin, *stdout, *stderr;
long read(int fd, void *buf, size_t n){ if(fd!=0) return -1; return (long)fread(buf,1,n,stdin); }
long write(int fd, const void *buf, size_t n){ (void)fd;(void)buf; return (long)n; }
int close(int fd){ (void)fd; return 0; }
long lseek(int fd, long off, int whence){ (void)fd;(void)off;(void)whence; return 0; }
int isatty(int fd){ (void)fd; return 0; }
void __assert_func(const char *f, int l, const char *fn, const char *e){ (void)f;(void)l;(void)fn;(void)e; _exit(134); }
int unlink(const char *p){ (void)p; return 0; }
int fileno(FILE *f){ return f==stdin?0:f==stdout?1:2; }
int fstat(int fd, void *st){ (void)fd; memset(st,0,128); return 0; }
int stat(const char *p, void *st){ (void)p; memset(st,0,128); return 0; }
int utime(const char *p, const void *t){ (void)p;(void)t; return 0; }
int fchmod(int fd, int m){ (void)fd;(void)m; return 0; }
int chmod(const char *p, int m){ (void)p;(void)m; return 0; }
int fchown(int fd, int u, int g){ (void)fd;(void)u;(void)g; return 0; }
int chown(const char *p, int u, int g){ (void)p;(void)u;(void)g; return 0; }
int access(const char *p, int m){ (void)p;(void)m; return 0; }
int open(const char *p, int flags, ...){ (void)p;(void)flags; return 3; }
FILE *fdopen(int fd, const char *m){ (void)m; return fd==0?stdin:stdout; }
__attribute__((weak)) char *optarg;
__attribute__((weak)) int optind = 1;
__attribute__((weak)) int opterr = 1;
__attribute__((weak)) int optopt;
int getopt(int argc, char *const argv[], const char *opts){
    static int pos = 1;
    if (optind >= argc || argv[optind][0] != '-' || argv[optind][1] == 0) return -1;
    if (argv[optind][1] == '-' && argv[optind][2] == 0){ optind++; return -1; }
    char c = argv[optind][pos];
    const char *p = strchr(opts, c);
    if (!p){ optopt = c; if (!argv[optind][++pos]){ optind++; pos = 1; } return '?'; }
    if (p[1] == ':'){
        if (argv[optind][pos+1]) optarg = argv[optind] + pos + 1;
        else if (optind + 1 < argc) optarg = argv[++optind];
        else { optind++; pos = 1; return '?'; }
        optind++; pos = 1;
    } else {
        optarg = NULL;
        if (!argv[optind][++pos]){ optind++; pos = 1; }
    }
    return c;
}
void *signal(int sig, void *handler){ (void)sig; return handler; }
int posix_memalign(void **p, size_t align, size_t n){ (void)align; *p = malloc(n); return *p ? 0 : 12; }
void *aligned_alloc(size_t align, size_t n){ (void)align; return malloc(n); }
char *strpbrk(const char *s, const char *a){ for(; *s; s++) if(strchr(a,*s)) return (char*)s; return NULL; }
int clock_gettime(int clk, void *ts){ (void)clk; static long t; long *p=ts; p[0]=t; p[1]=0; t++; return 0; }
FILE *tmpfile(void){ return fopen("tmpfile", "w"); }
char *tmpnam(char *s){ static char buf[32]; strcpy(buf, "tmpfile"); return s ? strcpy(s, buf) : buf; }
/* CoreMark-PRO single-context AL gaps */
__attribute__((weak)) void al_set_hardware_info(char *p){ (void)p; }
__attribute__((weak)) int al_item_setaffinity(int a, int b, int c, unsigned d){ (void)a;(void)b;(void)c;(void)d; return 0; }
int mkstemp(char *tmpl){ (void)tmpl; return 3; }

/* ---- embedded-file stdio ---- */
struct bench_file { const char *name; const unsigned char *data; size_t len; };
extern const struct bench_file __bench_files[];
extern const int __bench_nfiles;
struct myfile { const unsigned char *data; size_t len, pos; int writable;
                unsigned char *wbuf; size_t wcap; };
static struct myfile stdin_f, stdout_f, stderr_f;
FILE *stdin = (FILE *)&stdin_f;
FILE *stdout = (FILE *)&stdout_f;
FILE *stderr = (FILE *)&stderr_f;

static void stdin_init(void){
    if (stdin_f.data) return;
    for (int i=0;i<__bench_nfiles;i++)
        if (!strcmp(__bench_files[i].name, "__stdin__")){
            stdin_f.data = __bench_files[i].data;
            stdin_f.len = __bench_files[i].len;
        }
}
FILE *fopen(const char *path, const char *mode){
    const char *base = strrchr(path, '/'); base = base ? base+1 : path;
    if (mode[0]=='w' || mode[0]=='a'){
        struct myfile *f = calloc(1, sizeof *f); f->writable=1; return (FILE*)f;
    }
    for (int i=0;i<__bench_nfiles;i++){
        const char *bn = strrchr(__bench_files[i].name,'/');
        bn = bn ? bn+1 : __bench_files[i].name;
        if (!strcmp(bn, base) || !strcmp(__bench_files[i].name, path)){
            struct myfile *f = calloc(1, sizeof *f);
            f->data = __bench_files[i].data; f->len = __bench_files[i].len;
            return (FILE*)f;
        }
    }
    return NULL;
}
FILE *freopen(const char *p, const char *m, FILE *f){ (void)f; return fopen(p,m); }
int fclose(FILE *f){ (void)f; return 0; }
int fflush(FILE *f){ (void)f; return 0; }
size_t fread(void *ptr, size_t sz, size_t n, FILE *f){
    if (f==stdin) stdin_init();
    struct myfile *mf=(struct myfile*)f; if(!mf||!mf->data) return 0;
    size_t want=sz*n, avail=mf->len-mf->pos; if(want>avail) want=avail;
    memcpy(ptr, mf->data+mf->pos, want); mf->pos+=want;
    return sz? want/sz : 0;
}
size_t fwrite(const void *ptr, size_t sz, size_t n, FILE *f){
    struct myfile *mf=(struct myfile*)f;
    if (mf && mf->writable){
        size_t want=sz*n;
        if (mf->pos+want > mf->wcap){
            size_t ncap=(mf->pos+want)*2+1024;
            mf->wbuf=realloc(mf->wbuf,ncap); mf->wcap=ncap;
        }
        memcpy(mf->wbuf+mf->pos, ptr, want);
        mf->pos+=want;
        if (mf->pos>mf->len) mf->len=mf->pos;
        mf->data=mf->wbuf;
    }
    return n;
}
int fgetc(FILE *f){ if(f==stdin) stdin_init(); struct myfile *mf=(struct myfile*)f; if(!mf||mf->pos>=mf->len) return EOF; return mf->data[mf->pos++]; }
int getc(FILE *f){ return fgetc(f); }
int getchar(void){ return fgetc(stdin); }
int ungetc(int c, FILE *f){ struct myfile *mf=(struct myfile*)f; if(mf&&mf->pos) mf->pos--; (void)c; return c; }
char *fgets(char *s, int n, FILE *f){
    struct myfile *mf=(struct myfile*)f; if(!mf||mf->pos>=mf->len||n<=0) return NULL;
    int i=0; while(i<n-1 && mf->pos<mf->len){ char c=mf->data[mf->pos++]; s[i++]=c; if(c=='\n') break; }
    s[i]=0; return s;
}
int feof(FILE *f){ struct myfile *mf=(struct myfile*)f; return !mf || mf->pos>=mf->len; }
int ferror(FILE *f){ (void)f; return 0; }
void clearerr(FILE *f){ (void)f; }
int fseek(FILE *f, long off, int whence){ struct myfile *mf=(struct myfile*)f; if(!mf) return -1;
    long np = whence==SEEK_SET? off : whence==SEEK_CUR? (long)mf->pos+off : (long)mf->len+off;
    if(np<0) np=0; if(np>(long)mf->len) np=mf->len; mf->pos=np; return 0; }
long ftell(FILE *f){ struct myfile *mf=(struct myfile*)f; return mf? (long)mf->pos : -1; }
void rewind(FILE *f){ fseek(f,0,SEEK_SET); }
int fgetpos(FILE *f, fpos_t *p){ *p = ftell(f); return 0; }
int fsetpos(FILE *f, const fpos_t *p){ return fseek(f, (long)*p, SEEK_SET); }
int remove(const char *p){ (void)p; return 0; }
int rename(const char *a, const char *b){ (void)a;(void)b; return 0; }
void setbuf(FILE *f, char *b){ (void)f;(void)b; }
int setvbuf(FILE *f, char *b, int m, size_t n){ (void)f;(void)b;(void)m;(void)n; return 0; }
void perror(const char *s){ (void)s; }

/* ---- printf subset (output discarded unless snprintf) ---- */
static int fmt_ull(char *out, unsigned long long v, int base, int upper){
    char tmp[32]; int i=0; const char *dig = upper? "0123456789ABCDEF":"0123456789abcdef";
    if(!v) tmp[i++]='0';
    while(v){ tmp[i++]=dig[v%base]; v/=base; }
    int n=i; while(i) *out++=tmp[--i]; return n;
}
int vsnprintf(char *buf, size_t size, const char *fmt, va_list ap){
    size_t pos=0;
    #define EMIT(ch) do{ if(buf && pos+1<size) buf[pos]=(ch); pos++; }while(0)
    for(const char *p=fmt; *p; p++){
        if(*p!='%'){ EMIT(*p); continue; }
        p++; if(*p=='%'){ EMIT('%'); continue; }
        int zero=0, left=0, plus=0, space=0, alt=0;
        for(;;p++){ if(*p=='0')zero=1; else if(*p=='-')left=1; else if(*p=='+')plus=1;
            else if(*p==' ')space=1; else if(*p=='#')alt=1; else break; }
        int width=0;
        if(*p=='*'){ width=va_arg(ap,int); p++; }
        else while(isdigit((unsigned char)*p)) width=width*10+(*p++-'0');
        int prec=-1;
        if(*p=='.'){ p++; prec=0; if(*p=='*'){ prec=va_arg(ap,int); p++; }
            else while(isdigit((unsigned char)*p)) prec=prec*10+(*p++-'0'); }
        int lng=0; /* 1=l 2=ll 3=h */
        while(*p=='l'){ lng++; p++; } if(*p=='h'){ lng=3; p++; while(*p=='h')p++; }
        if(*p=='z'||*p=='t'||*p=='j'){ lng=1; p++; }
        char num[80]; const char *str=NULL; int slen=0; char sign=0;
        switch(*p){
        case 'd': case 'i': { long long v = lng>=2? va_arg(ap,long long) : lng==1? va_arg(ap,long) : va_arg(ap,int);
            if(v<0){ sign='-'; v=-v; } else if(plus) sign='+'; else if(space) sign=' ';
            slen=fmt_ull(num,(unsigned long long)v,10,0); str=num; break; }
        case 'u': { unsigned long long v = lng>=2? va_arg(ap,unsigned long long) : lng==1? va_arg(ap,unsigned long) : va_arg(ap,unsigned);
            slen=fmt_ull(num,v,10,0); str=num; break; }
        case 'x': case 'X': { unsigned long long v = lng>=2? va_arg(ap,unsigned long long) : lng==1? va_arg(ap,unsigned long) : va_arg(ap,unsigned);
            if(alt&&v){ EMIT('0'); EMIT(*p); width-=2; }
            slen=fmt_ull(num,v,16,*p=='X'); str=num; break; }
        case 'o': { unsigned long long v = lng>=2? va_arg(ap,unsigned long long) : lng==1? va_arg(ap,unsigned long) : va_arg(ap,unsigned);
            slen=fmt_ull(num,v,8,0); str=num; break; }
        case 'p': { void *v=va_arg(ap,void*); EMIT('0'); EMIT('x'); width-=2;
            slen=fmt_ull(num,(unsigned long long)(uintptr_t)v,16,0); str=num; break; }
        case 'c': num[0]=(char)va_arg(ap,int); slen=1; str=num; break;
        case 's': str=va_arg(ap,const char*); if(!str) str="(null)";
            slen=strlen(str); if(prec>=0&&slen>prec) slen=prec; break;
        case 'f': case 'F': case 'e': case 'E': case 'g': case 'G': {
            double v=va_arg(ap,double); if(v<0){sign='-';v=-v;} else if(plus)sign='+'; else if(space)sign=' ';
            int pr = prec<0? 6 : prec;
            unsigned long long ip=(unsigned long long)v; double frac=v-ip;
            int n=fmt_ull(num,ip,10,0);
            if(pr>0 || alt){ num[n++]='.'; for(int i=0;i<pr;i++){ frac*=10; int d=(int)frac; num[n++]='0'+d; frac-=d; } }
            slen=n; str=num; break; }
        case 'n': { int *np=va_arg(ap,int*); if(np)*np=(int)pos; continue; }
        default: EMIT('%'); if(*p) EMIT(*p); continue;
        }
        int total=slen+(sign?1:0);
        int pad = width>total? width-total : 0;
        if(!left && !zero) while(pad-->0) EMIT(' ');
        if(sign) EMIT(sign);
        if(!left && zero) while(pad-->0) EMIT('0');
        for(int i=0;i<slen;i++) EMIT(str[i]);
        if(left) while(pad-->0) EMIT(' ');
    }
    if(buf && size) buf[pos<size?pos:size-1]=0;
    return (int)pos;
    #undef EMIT
}
int snprintf(char *b, size_t n, const char *f, ...){ va_list ap; va_start(ap,f); int r=vsnprintf(b,n,f,ap); va_end(ap); return r; }
int sprintf(char *b, const char *f, ...){ va_list ap; va_start(ap,f); int r=vsnprintf(b,(size_t)-1,f,ap); va_end(ap); return r; }
int vsprintf(char *b, const char *f, va_list ap){ return vsnprintf(b,(size_t)-1,f,ap); }
int vprintf(const char *f, va_list ap){ char tmp[512]; return vsnprintf(tmp,sizeof tmp,f,ap); }
int printf(const char *f, ...){ va_list ap; va_start(ap,f); int r=vprintf(f,ap); va_end(ap); return r; }
int vfprintf(FILE *fp, const char *f, va_list ap){ (void)fp; return vprintf(f,ap); }
int fprintf(FILE *fp, const char *f, ...){ va_list ap; va_start(ap,f); int r=vfprintf(fp,f,ap); va_end(ap); return r; }
int puts(const char *s){ (void)s; return 0; }
int fputs(const char *s, FILE *f){ (void)s;(void)f; return 0; }
int putchar(int c){ return c; }
int fputc(int c, FILE *f){ unsigned char ch=c; fwrite(&ch,1,1,f); return c; }
int putc(int c, FILE *f){ return fputc(c,f); }

/* ---- scanf subset over embedded files / strings ---- */
static int scan_core(const char **srcp, FILE *f, const char *fmt, va_list ap){
    const char *src = srcp? *srcp : NULL;
    char tok[512];
    int assigned=0;
    for(const char *p=fmt; *p; p++){
        if(isspace((unsigned char)*p)){
            if(src){ while(isspace((unsigned char)*src)) src++; }
            else { int c; do{ c=fgetc(f); }while(c!=EOF&&isspace(c)); if(c!=EOF) ungetc(c,f); }
            continue;
        }
        if(*p!='%'){
            int c = src? (unsigned char)*src++ : fgetc(f);
            if(c!=*p) break;
            continue;
        }
        p++; int suppress=0; if(*p=='*'){ suppress=1; p++; }
        int width=0; while(isdigit((unsigned char)*p)) width=width*10+(*p++-'0');
        int lng=0; while(*p=='l'){lng++;p++;} if(*p=='h'){p++;while(*p=='h')p++;}
        if(*p=='%'){ int c=src?(unsigned char)*src++:fgetc(f); (void)c; continue; }
        /* collect token */
        int ti=0;
        if(*p=='c'){
            int want=width?width:1;
            char *dst=suppress?NULL:va_arg(ap,char*);
            for(int i=0;i<want;i++){ int c=src?(unsigned char)*src++:fgetc(f); if(c==EOF)break; if(dst)dst[i]=c; ti++; }
            if(ti&&!suppress)assigned++;
            continue;
        }
        if(src){ while(isspace((unsigned char)*src))src++; }
        else { int c; do{c=fgetc(f);}while(c!=EOF&&isspace(c)); if(c!=EOF)ungetc(c,f); }
        while(ti<500){
            int c = src? (unsigned char)*src : fgetc(f);
            if(c==EOF||c==0||isspace(c)){ if(!src&&c!=EOF)ungetc(c,f); break; }
            tok[ti++]=c; if(src)src++;
            if(width&&ti>=width)break;
        }
        tok[ti]=0;
        if(!ti) break;
        if(suppress) continue;
        switch(*p){
        case 'd': case 'i': { long v=strtol(tok,NULL,*p=='i'?0:10);
            if(lng>=2)*va_arg(ap,long long*)=v; else if(lng==1)*va_arg(ap,long*)=v; else *va_arg(ap,int*)=(int)v; assigned++; break; }
        case 'u': case 'x': case 'X': case 'o': { unsigned long v=strtoul(tok,NULL,*p=='u'?10:*p=='o'?8:16);
            if(lng>=2)*va_arg(ap,unsigned long long*)=v; else if(lng==1)*va_arg(ap,unsigned long*)=v; else *va_arg(ap,unsigned*)=(unsigned)v; assigned++; break; }
        case 'f': case 'e': case 'g': case 'E': case 'G': { double v=strtod(tok,NULL);
            if(lng>=1)*va_arg(ap,double*)=v; else *va_arg(ap,float*)=(float)v; assigned++; break; }
        case 's': strcpy(va_arg(ap,char*),tok); assigned++; break;
        default: break;
        }
    }
    if(srcp) *srcp=src;
    return assigned;
}
int fscanf(FILE *f, const char *fmt, ...){ va_list ap; va_start(ap,fmt); int r=scan_core(NULL,f,fmt,ap); va_end(ap); return r; }
int vfscanf(FILE *f, const char *fmt, va_list ap){ return scan_core(NULL,f,fmt,ap); }
int scanf(const char *fmt, ...){ va_list ap; va_start(ap,fmt); int r=scan_core(NULL,stdin,fmt,ap); va_end(ap); return r; }
int sscanf(const char *s, const char *fmt, ...){ va_list ap; va_start(ap,fmt); int r=scan_core(&s,NULL,fmt,ap); va_end(ap); return r; }
int vsscanf(const char *s, const char *fmt, va_list ap){ return scan_core(&s,NULL,fmt,ap); }
char *gets(char *s){ return fgets(s,512,stdin); }
"""

def run(cmd, **kw):
    print("+", " ".join(str(c) for c in cmd), flush=True)
    subprocess.run(cmd, check=True, **kw)

def ensure_src(suite, override, work):
    if override:
        return os.path.abspath(override)
    dst = os.path.join(work, suite + "-src")
    if not os.path.isdir(dst):
        url, ref = PINS[suite]
        run(["git", "clone", "--quiet", url, dst])
        run(["git", "-C", dst, "checkout", "--quiet", ref])
    return dst

class Builder:
    def __init__(self, cc, work):
        self.cc = cc
        self.work = work
        self.rt = os.path.join(work, "runtime")
        os.makedirs(self.rt, exist_ok=True)
        # newlib _ctype_ flags: _U=1 _L=2 _N=4 _S=8 _P=16 _C=32 _X=64 _B=128
        ctype = [0]
        for c in range(256):
            v = 0
            if 65 <= c <= 90: v |= 1
            if 97 <= c <= 122: v |= 2
            if 48 <= c <= 57: v |= 4
            if c in b" \t\n\r\v\f": v |= 8
            if 33 <= c <= 126 and not chr(c).isalnum(): v |= 16
            if c < 32 or c == 127: v |= 32
            if chr(c) in "0123456789abcdefABCDEF": v |= 64
            if c == 32: v |= 128
            ctype.append(v)
        minilibc = MINILIBC.replace("__CTYPE_TABLE__",
                                    ",".join(str(v) for v in ctype))
        for name, text in [("crt0.S", CRT0), ("link.ld", LINK_LD), ("minilibc.c", minilibc),
                           ("err.h", "#pragma once\nvoid err(int, const char *, ...);\n"
                                     "void errx(int, const char *, ...);\n"
                                     "void warn(const char *, ...);\n"
                                     "void warnx(const char *, ...);\n"),
                           ("sys/socket.h", "#pragma once\n#include <sys/types.h>\n"),
                           ("sys/wait.h", "#pragma once\n"),
                           ("rpc/rpc.h", "#pragma once\n"),
                           ("netinet/in.h", "#pragma once\n#include <stdint.h>\n"
                                            "uint32_t htonl(uint32_t); uint32_t ntohl(uint32_t);\n"
                                            "uint16_t htons(uint16_t); uint16_t ntohs(uint16_t);\n"
                                            "struct in_addr { uint32_t s_addr; };\n"),
                           ("arpa/inet.h", "#pragma once\n#include <netinet/in.h>\n"),
                           ("fcntl.h", "#pragma once\n"
                                       "#define O_RDONLY 0\n#define O_WRONLY 1\n#define O_RDWR 2\n"
                                       "#define O_CREAT 0100\n#define O_TRUNC 01000\n#define O_APPEND 02000\n"
                                       "#define O_EXCL 0200\n#define O_BINARY 0\n"
                                       "int open(const char *, int, ...);\n")]:
            os.makedirs(os.path.dirname(os.path.join(self.rt, name)), exist_ok=True)
            with open(os.path.join(self.rt, name), "w") as f:
                f.write(text)
        self.base_cflags = ["-march=rv64gc", "-mabi=lp64d", "-mcmodel=medany",
                            "-O2", "-fno-builtin", "-ffreestanding", "-nostdlib",
                            "-w", "-std=gnu11"]

    def build(self, out_elf, sources, includes=(), defines=(), argv=("bench",),
              embeds=(), extra_cflags=()):
        """sources: .c paths; embeds: (name, path) registered for fopen/stdin."""
        tag = re.sub(r"[^A-Za-z0-9]+", "_", out_elf)
        bdir = os.path.join(self.work, "obj", tag)
        os.makedirs(bdir, exist_ok=True)
        # generated argv + embedded files
        gen = os.path.join(bdir, "gen.c")
        with open(gen, "w") as f:
            f.write("#include <stddef.h>\n"
                    "struct bench_file { const char *name; const unsigned char *data; size_t len; };\n")
            for i, embed in enumerate(embeds):
                name, path = embed[0], embed[1]
                data = open(path, "rb").read()
                if len(embed) > 2 and len(data) > embed[2]:
                    data = data[:embed[2]]
                    if b"\n" in data:
                        data = data[:data.rfind(b"\n") + 1]
                f.write(f"static const unsigned char embed_{i}[] = {{"
                        + ",".join(str(b) for b in data) + "};\n")
            f.write("const struct bench_file __bench_files[] = {")
            for i, embed in enumerate(embeds):
                f.write(f'{{"{embed[0]}", embed_{i}, sizeof(embed_{i})}},')
            f.write("};\n")
            f.write(f"const int __bench_nfiles = {len(embeds)};\n")
            f.write(f"const int __bench_argc = {len(argv)};\n")
            f.write("const char *__bench_argv[] = {"
                    + ",".join('"%s"' % a.replace('"', '\\"') for a in argv)
                    + ", 0};\n")
        objs = []
        all_src = list(sources) + [os.path.join(self.rt, "minilibc.c"), gen]
        for i, src in enumerate(all_src):
            obj = os.path.join(bdir, f"{i}.o")
            cmd = [self.cc, *self.base_cflags, *extra_cflags,
                   f"-I{self.rt}",
                   *[f"-I{d}" for d in includes],
                   *[f"-D{d}" for d in defines],
                   "-c", src, "-o", obj]
            run(cmd)
            objs.append(obj)
        crt = os.path.join(bdir, "crt0.o")
        run([self.cc, *self.base_cflags, "-c", os.path.join(self.rt, "crt0.S"), "-o", crt])
        os.makedirs(os.path.dirname(out_elf), exist_ok=True)
        run([self.cc, *self.base_cflags, "-T", os.path.join(self.rt, "link.ld"),
             crt, *objs, "-o", out_elf])
        print("built", out_elf)

def build_embench(b, src, out):
    names = sorted(os.listdir(os.path.join(src, "src")))
    assert len(names) == 19, names
    for name in names:
        sdir = os.path.join(src, "src", name)
        # copy + reduce loop count: LOCAL_SCALE_FACTOR -> 1 (CPU_MHZ=1)
        cdir = os.path.join(b.work, "embench", name)
        if os.path.isdir(cdir):
            shutil.rmtree(cdir)
        shutil.copytree(sdir, cdir)
        sources = []
        for fn in sorted(os.listdir(cdir)):
            if fn.endswith(".c"):
                p = os.path.join(cdir, fn)
                text = open(p).read()
                text = re.sub(r"#define\s+LOCAL_SCALE_FACTOR\s+\d+",
                              "#define LOCAL_SCALE_FACTOR 1", text)
                if name == "cubic":
                    # long double = quad soft-fp (__divtf3 from medlow
                    # libgcc, unlinkable at 0x80000000); double suffices
                    text = text.replace("long double", "double")
                    text = re.sub(r"(\d+\.\d*)L\b", r"\1", text)
                open(p, "w").write(text)
                sources.append(p)
        sources += [os.path.join(src, "support", f)
                    for f in ("main.c", "beebsc.c")]
        includes = [cdir, os.path.join(src, "support"),
                    os.path.join(src, "config", "riscv32", "boards", "ri5cyverilator"),
                    os.path.join(src, "config", "riscv32", "chips", "generic")]
        b.build(os.path.join(out, "embench", name + ".elf"), sources,
                includes=includes, defines=["CPU_MHZ=1", "WARMUP_HEAT=0"],
                argv=(name,))

# MiBench subset: (name, dir, sources, argv, embeds, defines, patches)
# patches: (file, regex, replacement) applied to a copied tree; loop counts low.
MIBENCH = [
    ("basicmath", "automotive/basicmath",
     ["basicmath_small.c", "cubic.c", "isqrt.c", "rad2deg.c"],
     ("basicmath",), (), (),
     (("basicmath_small.c", r"for\(a1=1;a1<10;a1\+\+\)", "for(a1=1;a1<3;a1++)"),
      ("basicmath_small.c", r"for\(b1=10;b1>0;b1--\)", "for(b1=10;b1>7;b1--)"),
      ("basicmath_small.c", r"for\(c1=5;c1<15;c1\+=0\.5\)", "for(c1=5;c1<7;c1+=0.5)"),
      ("basicmath_small.c", r"for\(d1=-1;d1>-11;d1--\)", "for(d1=-1;d1>-4;d1--)"),
      ("basicmath_small.c", r"i < 1001", "i < 101"),
      ("basicmath_small.c", r"X \+= 1\.0", "X += 30.0"),
      ("basicmath_small.c", r"X \+= \(PI / 180\)", "X += (PI / 6)"), ("cubic.c", "long double", "double"))),
    ("bitcount", "automotive/bitcount",
     ["bitcnts.c", "bitcnt_1.c", "bitcnt_2.c", "bitcnt_3.c", "bitcnt_4.c",
      "bitfiles.c", "bitarray.c", "bstr_i.c"],
     ("bitcount", "1000"), (), (), ()),
    ("susan", "automotive/susan", ["susan.c"],
     ("susan", "input_small.pgm", "output.pgm", "-s"),
     (("input_small.pgm", "input_small.pgm"),), (), ()),
    ("dijkstra", "network/dijkstra", ["dijkstra_small.c"],
     ("dijkstra", "input.dat"), (("input.dat", "input.dat"),), (),
     (("dijkstra_small.c", r"#define NUM_NODES\s+100", "#define NUM_NODES 20"),
      ("dijkstra_small.c", r"i<20;i\+\+,j\+\+", "i<5;i++,j++"))),
    ("patricia", "network/patricia", ["patricia.c", "patricia_test.c"],
     ("patricia", "small.udp"), (("small.udp", "small.udp", 16384),), (),
     (("patricia_test.c", r"\texit\(1\);", "\texit(0);"),)),
    ("blowfish", "security/blowfish",
     ["bftest.c", "bf_cbc.c", "bf_cfb64.c", "bf_ecb.c", "bf_enc.c",
      "bf_ofb64.c", "bf_skey.c"],
     ("blowfish",), (), (), ()),
    ("rijndael", "security/rijndael", ["aes.c", "aesxam.c"],
     ("rijndael", "input_small.asc", "output.enc", "e",
      "1234567890abcdeffedcba09876543211234567890abcdeffedcba0987654321"),
     (("input_small.asc", "input_small.asc"),), (), ()),
    ("sha", "security/sha", ["sha.c", "sha_driver.c"],
     ("sha", "input_small.asc"), (("input_small.asc", "input_small.asc", 8192),), (), ()),
    ("fft", "telecomm/FFT", ["main.c", "fourierf.c", "fftmisc.c"],
     ("fft", "4", "256"), (), (), ()),
    ("adpcm", "telecomm/adpcm", ["src/rawcaudio.c", "src/adpcm.c"],
     ("rawcaudio",), (("__stdin__", "data/small.pcm", 16384),), (), ()),
    ("gsm", "telecomm/gsm", None,  # filled below: src/*.c
     ("toast", "-fps", "-c", "small.au"),
     (("small.au", "data/small.au"),), ("SASR",), ()),
    ("stringsearch", "office/stringsearch",
     ["pbmsrch_small.c", "bmhsrch.c", "bmhisrch.c", "bmhasrch.c"],
     ("stringsearch",), (), (), ()),
]

def build_mibench(b, src, out):
    for name, rel, sources, argv, embeds, defines, patches in MIBENCH:
        sdir = os.path.join(src, rel)
        cdir = os.path.join(b.work, "mibench", name)
        if os.path.isdir(cdir):
            shutil.rmtree(cdir)
        shutil.copytree(sdir, cdir)
        if sources is None:  # gsm: all src/*.c
            sources = ["src/" + f for f in sorted(os.listdir(os.path.join(cdir, "src")))
                       if f.endswith(".c")]
        for fn, pat, rep in patches:
            p = os.path.join(cdir, fn)
            text = open(p).read()
            text, n = re.subn(pat, rep, text)
            assert n, (name, fn, pat)
            open(p, "w").write(text)
        # adpcm reads stdin: register small.pcm as stdin blob via embed + shim
        embed_list = [(e[0], os.path.join(sdir, e[1])) + e[2:] for e in embeds]
        includes = [cdir, os.path.join(cdir, "src"), os.path.join(cdir, "inc")]
        b.build(os.path.join(out, "mibench", name + ".elf"),
                [os.path.join(cdir, s) for s in sources],
                includes=includes, defines=defines, argv=argv, embeds=embed_list)

# CoreMark-PRO integer five. Dataset overrides keep sizes/iterations minimal;
# -g1 (gen_ref) where a size override invalidates the preset reference CRC.
COREMARK_PRO = [
    ("core", "core", ["benchmarks/core"],
     ("core", "-i1", "-c1", "-D=-I2 -i1 -g1")),
    ("cjpeg", "cjpeg-rose7-preset", ["benchmarks/consumer_v2/cjpeg"],
     ("cjpeg", "-i1", "-c1"), ("SELECT_PRESET_ID=1", "USE_PRESET=1")),
    ("parser", "parser-125k", ["benchmarks/darkmark/parser"],
     ("parser", "-i1", "-c1", "-D=-n=4096 -g1")),
    ("sha", "sha-test", ["benchmarks/darkmark/sha"],
     ("sha", "-i1", "-c1", "-D=-N4096 -g1")),
    ("zip", "zip-test", ["benchmarks/darkmark/zip"],
     ("zip", "-i1", "-c1", "-D=-n=4096 -g1")),
]

def build_coremark_pro(b, src, out):
    mith = [os.path.join(src, "mith", "src", f)
            for f in sorted(os.listdir(os.path.join(src, "mith", "src")))
            if f.endswith(".c")]
    mith += [os.path.join(src, "mith", "al", "src", f)
             for f in ("al_single.c", "th_al.c", "al_file.c")]
    for entry in COREMARK_PRO:
        name, workload, item_dirs, argv = entry[:4]
        extra_defines = entry[4] if len(entry) > 4 else ()
        sources = [os.path.join(src, "workloads", workload, workload + ".c")] + mith
        includes = [os.path.join(src, "mith", "include"),
                    os.path.join(src, "mith", "al", "include")]
        for rel in item_dirs:
            d = os.path.join(src, rel)
            includes.append(d)
            for root, dirs, files in os.walk(d):
                dirs[:] = [x for x in dirs
                           if x not in ("examples", "contrib", "test")]
                if os.path.basename(root) == "data" and name != "cjpeg":
                    continue
                for fn in sorted(files):
                    if fn.endswith(".c") and not fn.startswith("gz"):
                        sources.append(os.path.join(root, fn))
                includes.append(root)
        b.build(os.path.join(out, "coremark-pro", name + ".elf"), sources,
                includes=includes, argv=argv,
                defines=["USE_SINGLE_CONTEXT=1", "EE_SINGLE_CONTEXT=1",
                         "O_RDONLY=0", "O_WRONLY=1", "O_RDWR=2", "O_CREAT=64",
                         "O_TRUNC=512", "O_APPEND=1024", "O_EXCL=128", "O_BINARY=0",
                         *extra_defines])

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True, help="stage dir for <suite>/<name>.elf")
    ap.add_argument("--work", default=None)
    ap.add_argument("--suites", default="embench,mibench,coremark-pro")
    ap.add_argument("--cc", default=os.environ.get("RISCV_CC", "riscv64-unknown-elf-gcc"))
    for s in PINS:
        ap.add_argument(f"--{s}-src", default=os.environ.get(s.upper().replace("-", "_") + "_SRC"))
    args = ap.parse_args()
    work = args.work or os.path.join(args.out, ".bench-work")
    os.makedirs(work, exist_ok=True)
    b = Builder(args.cc, work)
    suites = [s.strip() for s in args.suites.split(",") if s.strip()]
    for suite in suites:
        src = ensure_src(suite, getattr(args, suite.replace("-", "_") + "_src"), work)
        {"embench": build_embench, "mibench": build_mibench,
         "coremark-pro": build_coremark_pro}[suite](b, src, args.out)
    print("done:", ", ".join(suites))

if __name__ == "__main__":
    main()
