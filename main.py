import os,json,urllib.request as R
U=os.environ['MAKEFUN_ENV_URL']
D=((1,1),(1,-1),(-1,1),(-1,-1))
ST=[];JM=[];PM=[];PK=[];NM=[]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);S=[];J=[]
 for dr,df in D:
  a=r+dr;b=f+df
  S.append(a*4+(b-(a&1))//2 if 0<=a<8 and 0<=b<8 else -1)
  c=r+2*dr;d=f+2*df
  J.append((c*4+(d-(c&1))//2,a*4+(b-(a&1))//2) if 0<=c<8 and 0<=d<8 else (-1,-1))
 ST.append(S);JM.append(J)
 PM.append(6*r+(3 if 2<=f<=5 else 0));PK.append(6-abs(r-3)-abs(f-3));NM.append('abcdefgh'[f]+str(r+1))
PR=PM[::-1];KR=PK[::-1]
N=[0];TT={};BUD=20000
class O(Exception):pass
def ap(B,t,s,g,c):
 m=2*t;e=2-m;A=list(B);k=(B[m+1]>>s)&1
 A[m+k]&=~(1<<s);A[e]&=~c;A[e+1]&=~c
 A[m+1 if k or (t==0 and g>=28) or (t==1 and g<4) else m]|=1<<g
 return tuple(A)
def gen(B,t):
 m=2*t;e=2-m;oc=B[0]|B[1]|B[2]|B[3];cp=[];q=[];pc=B[m]|B[m+1]
 while pc:
  l=pc&-pc;i=l.bit_length()-1;pc^=l
  ds=(0,1,2,3) if (B[m+1]>>i)&1 else (0,1) if t==0 else (2,3)
  st=[(B,i,[i],0)]
  while st:
   b,s,pa,cn=st.pop();ex=0
   for d in ds:
    ln,jp=JM[s][d]
    if ln>=0 and (b[e]|b[e+1])>>jp&1 and not (b[0]|b[1]|b[2]|b[3])>>ln&1:
     ex=1;nb=ap(b,t,s,ln,1<<jp)
     if (t==0 and ln>=28) or (t==1 and ln<4):cp.append((nb,pa+[ln],cn+1))
     else:st.append((nb,ln,pa+[ln],cn+1))
   if not ex and cn:cp.append((b,pa,cn))
  for d in ds:
   g=ST[i][d]
   if g>=0 and not oc>>g&1:q.append((ap(B,t,i,g,0),[i,g],0))
 return cp or q
def S(b,T):
 v=0
 while b:
  l=b&-b;v+=T[l.bit_length()-1];b^=l
 return v
def ev(B,t):
 v=100*(B[0].bit_count()-B[2].bit_count())+250*(B[1].bit_count()-B[3].bit_count())+S(B[0],PM)+S(B[1],PK)-S(B[2],PR)-S(B[3],KR)
 return v if t==0 else -v
def st(k,d,f,v,pa):
 if len(TT)>99999:TT.clear()
 TT[k]=(d,f,v,pa)
def ordr(mv,k):
 cp=sorted([x for x in mv if x[2]],key=lambda x:-x[2]);q=[x for x in mv if not x[2]];mv=cp+q
 e=TT.get(k)
 if e and e[3]:
  for i,x in enumerate(mv):
   if x[1]==e[3]:return [x]+mv[:i]+mv[i+1:]
 return mv
def ab(B,t,d,a,b,pl,nc):
 N[0]+=1
 if N[0]>BUD:raise O
 if nc>=40:return 0
 if d==0:return qs(B,t,a,b,pl,nc)
 k=(B[0],B[1],B[2],B[3],t);e=TT.get(k);oa=a
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1:a=max(a,e[2])
  else:b=min(b,e[2])
  if a>=b:return e[2]
 mv=gen(B,t)
 if not mv:return -99999+pl
 bv=-999999;bs=None
 for nb,pa,cn in ordr(mv,k):
  v=-ab(nb,1-t,d-1,-b,-a,pl+1,0 if cn else nc+1)
  if v>=b:st(k,d,1,v,pa);return v
  if v>bv:bv=v;bs=pa
  if v>a:a=v
 st(k,d,0 if bv>oa else 2,bv,bs)
 return bv
def qs(B,t,a,b,pl,nc):
 N[0]+=1
 if N[0]>BUD:raise O
 if nc>=40:return 0
 v=ev(B,t)
 if v>=b:return b
 if v>a:a=v
 mv=gen(B,t)
 if not mv:return -99999+pl
 for nb,pa,cn in mv:
  if not cn:break
  v=-qs(nb,1-t,-b,-a,pl+1,0)
  if v>=b:return v
  if v>a:a=v
 return a
def best(B,t,nc):
 mv=gen(B,t)
 if not mv:return None
 if len(mv)==1:return mv[0]
 N[0]=0;bm=mv[0]
 for d in range(1,16):
  try:
   a=-999999;b=999999;bv=-999999;bs=None
   for nb,pa,cn in ordr(mv,(B[0],B[1],B[2],B[3],t)):
    v=-ab(nb,1-t,d-1,-b,-a,1,0 if cn else nc+1)
    if v>bv:bv=v;bs=(nb,pa,cn)
    if v>a:a=v
  except O:break
  bm=bs
 return bm
def post(p,o):
 r=R.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':''})
 return json.loads(R.urlopen(r).read())
def parse(s):
 p=s.split();B=[0,0,0,0]
 for i,c in enumerate(p[0]):
  if c=='b':B[0]|=1<<i
  elif c=='B':B[1]|=1<<i
  elif c=='w':B[2]|=1<<i
  elif c=='W':B[3]|=1<<i
 return B,0 if p[1]=='b' else 1,int(p[2])
while 1:
 g=post('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  B,t,nc=parse(g['position']);mv=best(B,t,nc)
  if mv is None:g=post('/resign',{'game':g['game']});continue
  try:g=post('/move',{'game':g['game'],'move':''.join(NM[i] for i in mv[1])})
  except Exception:
   try:g=post('/move',{'game':g['game'],'move':g['legal_moves'][0]})
   except Exception:g=post('/resign',{'game':g['game']})
