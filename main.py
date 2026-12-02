import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit()
R=[255<<(8*r) for r in range(8)]
C=0x3C3C3C3C0000
G=0x8181818181818181
A=(0,0,2,4,7,11,16,0)
N=24000
M=100000
T={}
n=[0]
def B(i,d,ok):return(1<<i+d)if ok else 0
def t(i):
 f=i&7;r=i>>3
 return((B(i,7,f and r<7),B(i,9,f<7 and r<7)),(B(i,-7,f<7 and r),B(i,-9,f and r)),((B(i,7,f>1 and r<6),B(i,14,f>1 and r<6)),(B(i,9,f<6 and r<6),B(i,18,f<6 and r<6))),((B(i,-7,f<6 and r>1),B(i,-14,f<6 and r>1)),(B(i,-9,f>1 and r>1),B(i,-18,f>1 and r>1))))
SD,SU,JD,UJ=zip(*map(t,range(64)))
class Q(Exception):pass
def P(p,b):
 q=u.Request(E+p,data=json.dumps(b).encode())
 try:
  with u.urlopen(q) as r:return json.load(r)
 except Exception as e:sys.exit(str(e))
def S(p):
 f=p.split();x=[0]*4
 for i,ch in enumerate(f[0]):
  r=i//4
  if ch!='.':x['bBwW'.index(ch)]|=1<<(r*8+(i%4)*2+r%2)
 return x[0],x[1],x[2],x[3],f[1]=='b'
def J(b,k,om,ok,em,ek,B,p,c,o):
 i=b.bit_length()-1;e=em|ek;z=om|ok|em|ek|b;f=0
 for m,l in (JD[i]if B or k else())+(UJ[i]if(not B)or k else()):
  if m&e and l and not l&z:
   f=1;g=em&~m;h=ek&~m;w=(not k)and bool(l&(R[7]if B else R[0]))
   if w:o.append((p[0],l,c|m,p+(l,),k,1))
   else:J(l,k,om,ok,g,h,B,p+(l,),c|m,o)
 if not f and len(p)>1:o.append((p[0],b,c,p,k,0))
def V(bm,bk,wm,wk,B):
 if B:om,ok,em,ek=bm,bk,wm,wk
 else:om,ok,em,ek=wm,wk,bm,bk
 o=[];p=om|ok
 while p:
  b=p&-p;p^=b;J(b,bool(b&ok),om&~b,ok&~b,em,ek,B,(b,),0,o)
 if o:return o
 e=~(bm|bk|wm|wk);p=om
 while p:
  b=p&-p;p^=b;i=b.bit_length()-1
  for l in (SD[i]if B else SU[i]):
   if l&e:o.append((b,l,0,(b,l),0,bool(l&(R[7]if B else R[0]))))
 p=ok
 while p:
  b=p&-p;p^=b;i=b.bit_length()-1
  for l in SD[i]+SU[i]:
   if l&e:o.append((b,l,0,(b,l),1,0))
 return o
def Y(bm,bk,wm,wk,B,m):
 f,t,c,p,k,w=m
 if B:
  if k:bk^=f;bk|=t
  elif w:bm^=f;bk|=t
  else:bm^=f;bm|=t
  wm&=~c;wk&=~c
 else:
  if k:wk^=f;wk|=t
  elif w:wm^=f;wk|=t
  else:wm^=f;wm|=t
  bm&=~c;bk&=~c
 return bm,bk,wm,wk
def W(bm,bk,wm,wk):
 m=100*(bm.bit_count()-wm.bit_count())+130*(bk.bit_count()-wk.bit_count())
 s=m
 for r in range(8):s+=A[r]*(bm&R[r]).bit_count()-A[7-r]*(wm&R[r]).bit_count()
 s+=3*((bm&C).bit_count()-(wm&C).bit_count())-((bm&G).bit_count()-(wm&G).bit_count())
 s+=8*((bm&R[0]&0x44).bit_count()-(wm&0x22<<56).bit_count())+4*((bm&R[0]&0x10).bit_count()-(wm&8<<56).bit_count())
 s+=3*((bk&C).bit_count()-(wk&C).bit_count())-2*((bk&G).bit_count()-(wk&G).bit_count())
 p=(bm|bk|wm|wk).bit_count()
 return s+m*(24-p)//96
def X(bm,bk,wm,wk,B,a,be,pl):
 n[0]+=1
 if n[0]>N:raise Q
 o=V(bm,bk,wm,wk,B)
 if not o:return -M+pl
 if not o[0][2]:return (1 if B else-1)*W(bm,bk,wm,wk)
 o.sort(key=lambda m:-m[2].bit_count());v=-M
 for m in o:
  x=Y(bm,bk,wm,wk,B,m);s=-X(x[0],x[1],x[2],x[3],not B,-be,-a,pl+1)
  if s>v:v=s
  if s>a:a=s
  if a>=be:return be
 return v
def Z(bm,bk,wm,wk,B,d,a,be,pl):
 n[0]+=1
 if n[0]>N:raise Q
 if d<=0:return X(bm,bk,wm,wk,B,a,be,pl)
 m=V(bm,bk,wm,wk,B)
 if not m:return -M+pl
 k=(bm,bk,wm,wk,B);e=T.get(k)
 if e and e[0]>=d and abs(e[1])<M-1000:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 m.sort(key=lambda x:(0 if e and x==e[3] else 1,-x[2].bit_count(),-x[5]))
 v=-M;bmv=m[0];f=2
 for x in m:
  y=Y(bm,bk,wm,wk,B,x);s=-Z(y[0],y[1],y[2],y[3],not B,d-1,-be,-a,pl+1)
  if s>v:v=s;bmv=x
  if s>a:a=s;f=0
  if a>=be:
   f=1
   break
 if abs(v)<M-1000:T[k]=(d,v,f,bmv)
 return v
def H(m):
 return ''.join('abcdefgh'[i%8]+str(i//8+1)for i in[b.bit_length()-1 for b in m[3]])
def D(bm,bk,wm,wk,B):
 m=V(bm,bk,wm,wk,B)
 if len(m)==1:return H(m[0])
 n[0]=0;best=m[0]
 for d in range(1,13):
  try:
   m.sort(key=lambda x:0 if x==best else 1);bs=-M;b=m[0];a=-M
   for x in m:
    y=Y(bm,bk,wm,wk,B,x);s=-Z(y[0],y[1],y[2],y[3],not B,d-1,-M,-a,1)
    if s>bs:bs=s;b=x
    if s>a:a=s
   best=b
  except Q:break
 return H(best)
while True:
 g=P('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  mv=D(*S(g['position']))
  if mv not in g['legal_moves']:mv=g['legal_moves'][0]
  g=P('/move',{'game':g['game'],'move':mv})
