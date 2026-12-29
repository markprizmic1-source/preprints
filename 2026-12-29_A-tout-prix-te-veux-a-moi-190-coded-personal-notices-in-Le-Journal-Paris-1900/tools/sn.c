#include <string.h>
#include <stdlib.h>
// decode raw snappy elements from src[p..n) with unknown history; returns out length, -1 when desynced early
long dec(const unsigned char*s,long p,long n,unsigned char*o,long cap,long*endp){
 long q=65536; memset(o,1,65536); 
 while(p<n){unsigned c=s[p],t=c&3;long len,off;long p0=p;
  if(t==0){len=(c>>2)+1;p++;if(len>60){int b=len-60;if(p+b>n){p=p0;break;}len=0;for(int i=0;i<b;i++)len|=(long)s[p+i]<<(8*i);len++;p+=b;if(len>65536){*endp=p0;return -q;}}
   if(p+len>n){p=p0;break;} if(q+len>cap)break; memcpy(o+q,s+p,len);p+=len;q+=len;}
  else{ if(t==1){if(p+2>n)break;len=((c>>2)&7)+4;off=((c>>5)<<8)|s[p+1];p+=2;}
   else if(t==2){if(p+3>n)break;len=(c>>2)+1;off=s[p+1]|s[p+2]<<8;p+=3;}
   else {*endp=p0;return -q;}
   if(off==0||off>65535){*endp=p0;return -q;}
   if(q+len>cap)break; for(long i=0;i<len;i++)o[q+i]=o[q+i-off];q+=len;}
 }
 *endp=p;return q;}
// find record with nch characters: returns position of length prefix
// also fills chain recs
long recs(const unsigned char*o,long n,long*pos,long*bytes,long*chars,long max){
 // cumulative continuation count
 int*cu=malloc((n+1)*sizeof(int));cu[0]=0;for(long i=0;i<n;i++)cu[i+1]=cu[i]+((o[i]&0xC0)==0x80);
 long k=0;
 for(long p=0;p+4<n&&k<max;){unsigned v=o[p]|o[p+1]<<8|o[p+2]<<16|(unsigned)o[p+3]<<24;
  if(o[p+3]==0&&v>300&&p+4+v<=n){ long e=p+4+v; int ok=0;
   if(e+4<n){unsigned w=o[e]|o[e+1]<<8|o[e+2]<<16|(unsigned)o[e+3]<<24; if(o[e+3]==0&&w<6000000){ // text must contain no NUL near the ends
      ok=!memchr(o+p+4,0,v)&&memchr(o+e,0,4)!=0;} }
   else ok=!memchr(o+p+4,0,v);
   if(ok){pos[k]=p;bytes[k]=v;chars[k]=v-(cu[e]-cu[p+4]);k++;p=e;continue;}
  } p++; }
 free(cu);return k;}
