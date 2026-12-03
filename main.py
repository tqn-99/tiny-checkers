import json as j,os
import urllib.request as u
E=os.environ['MAKEFUN_ENV_URL']
D=(1,1,-1,-1);F=(-1,1,-1,1)
S=[[-1]*4 for _ in range(32)];P=[[-1]*4 for _ in range(32)]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  a=r+D[d];b=f+F[d]
  if 0<=a<8 and 0<=b<8:S[q][d]=a*4+(b>>1)
for q in range(32):
 for d in range(4):
  t=S[q][d];P[q][d]=S[t][d] if t>=0 else-1
C=(15<<28,15)
PS='0<7<333139958<<6:@@<AEE?FHHH2220,25/285/28;58>;55;>85;82/582/52,'
M=[ord(c)-50 for c in PS[:32]];G=[ord(c)-50 for c in PS[32:]]
V=175;T=100000;N=[0];L=10000;TT={};KL={}
def b(m):
 while m:
  x=m&-m;yield x.bit_length()-1;m&=m-1
def g(B,W,K,s,np=1):
 J=P;Y=S
 u=B if s==0 else W;t=W if s==0 else B;o=B|W;c=C[s];o2=[];sn=set()
 def r(f,q,kg,ds,o3,t3,cp,pa):
  an=False
  for d in ds:
   l=J[q][d]
   if l<0 or (o3>>l)&1:continue
   md=Y[q][d]
   if not (t3>>md)&1:continue
   an=True;v=cp|(1<<md)
   if not kg and (c>>l)&1:
    k=(f,l,v)
    if k not in sn:sn.add(k);o2.append((f,l,v,1,pa+(l,) if np else(f,l)))
   else:r(f,l,kg,ds,o3&~(1<<md),t3&~(1<<md),v,pa+(l,) if np else(f,l))
  if not an and cp:
   k=(f,q,cp)
   if k not in sn:sn.add(k);o2.append((f,q,cp,0,pa))
 for q in b(u):
  kg=(K>>q)&1;ds=(0,1,2,3) if kg else((0,1) if s==0 else(2,3));r(q,q,kg,ds,o&~(1<<q),t,0,(q,))
 if o2:return o2,1
 for q in b(u):
  kg=(K>>q)&1;ds=(0,1,2,3) if kg else((0,1) if s==0 else(2,3))
  for d in ds:
   t2=Y[q][d]
   if t2>=0 and not (o>>t2)&1:o2.append((q,t2,0,not kg and (c>>t2)&1,(q,t2)))
 return o2,0
def y(B,W,K,s,m):
 f,t,cp,cr,_=m
 if s==0:B&=~(1<<f);B&=~cp;B|=1<<t;W&=~cp
 else:W&=~(1<<f);W&=~cp;W|=1<<t;B&=~cp
 if (K>>f)&1 or cr:K|=1<<t
 K&=~(1<<f)
 return B,W,K
def e(B,W,K,s):
 m=0;p=0
 for q in b(B):
  if (K>>q)&1:m+=V;p+=G[q]
  else:m+=100;p+=M[q]
 for q in b(W):
  z=31-q
  if (K>>q)&1:m-=V;p-=G[z]
  else:m-=100;p-=M[z]
 n=(B|W).bit_count();v=m+p+m*(24-n)//96
 return v if s==0 else-v
class A(Exception):pass
def cv(m,K):
 v=0;c=m[2]
 while c:
  q=(c&-c).bit_length()-1;v+=V if (K>>q)&1 else 100;c&=c-1
 return v
def h(B,W,K,s,d,a,b,p,n):
 N[0]+=1
 if N[0]>L:raise A
 if n>=40:return 0
 k=(B,W,K,s);t=TT.get(k);tm=None
 if t and t[0]>=d:
  f=t[2]
  if f==0 or f==1 and t[1]>=b or f==2 and t[1]<=a:return t[1]
  tm=t[3]
 mv,cp=g(B,W,K,s,0)
 if not mv:return -T+p
 if d<=0 and not cp:return e(B,W,K,s)
 mv.sort(key=lambda z:(0 if tm and z[:3]==tm[:3] else 1,-cv(z,K),-z[3],-KL.get((p,)+z[:2],0)))
 be=-T-1;bm=mv[0];al=a
 for i,z in enumerate(mv):
  B2,W2,K2=y(B,W,K,s,z);q2=0 if z[2] else n+1
  if i>=3 and d>=3 and not z[2] and not z[3]:
   r=d-3 if d>=4 else d-2
   sc=-h(B2,W2,K2,1-s,r,-al-1,-al,p+1,q2)
   if sc>al:sc=-h(B2,W2,K2,1-s,d-1,-b,-al,p+1,q2)
  elif i==0:sc=-h(B2,W2,K2,1-s,d-1,-b,-al,p+1,q2)
  else:
   sc=-h(B2,W2,K2,1-s,d-1,-al-1,-al,p+1,q2)
   if al<sc<b:sc=-h(B2,W2,K2,1-s,d-1,-b,-al,p+1,q2)
  if sc>be:be=sc;bm=z
  if sc>al:al=sc
  if al>=b:KL[(p,)+z[:2]]=KL.get((p,)+z[:2],0)+1;break
 TT[k]=(d,be,(be>=b)+2*(be<=a),bm)
 return be
def R(B,W,K,s,n):
 mv,cp=g(B,W,K,s)
 if len(mv)==1:return mv[0]
 N[0]=0;be=mv[0];d=1
 try:
  while d<=64:
   sc=[];best=-T-1
   for i,z in enumerate(mv):
    B2,W2,K2=y(B,W,K,s,z);q2=0 if z[2] else n+1
    if i==0:v=-h(B2,W2,K2,1-s,d-1,-T-1,T+1,1,q2)
    else:
     v=-h(B2,W2,K2,1-s,d-1,-best-1,-best,1,q2)
     if v>best:v=-h(B2,W2,K2,1-s,d-1,-T-1,-best,1,q2)
    sc.append((v,z))
    if v>best:best=v
   sc.sort(key=lambda x:-x[0]);be=sc[0][1];mv=[z for _,z in sc];d+=1
 except A:pass
 return be
def Q(p,b):
 try:return j.load(u.urlopen(E+p,j.dumps(b).encode())),None
 except:return None,1
def Z(sq):
 r=sq>>2;f=(sq&3)*2+(r&1);return 'abcdefgh'[f]+str(r+1)
while 1:
 v,er=Q('/game',{})
 if er or v is None or v['status']=='done':break
 while v['status']=='your_move':
  s,sd,nc=v['position'].split();B=W=K=0
  for i,ch in enumerate(s):
   if ch!='.':
    z=1<<i
    if ch in 'bB':B|=z
    if ch in 'wW':W|=z
    if ch in 'BW':K|=z
  sd=0 if sd=='b' else 1
  mv=R(B,W,K,sd,int(nc));ms=''.join(Z(x) for x in mv[4]);lg=v['legal_moves']
  v,er=Q('/move',{'game':v['game'],'move':ms})
  if er:
   v,er=Q('/move',{'game':v['game'],'move':lg[0]})
