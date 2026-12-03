import json as j,os,urllib.request as q
E=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
NB=[tuple(x*4+(y-x%2)//2 if 0<=x<8 and 0<=y<8 else -1 for x,y in((i//4+a,(i%4)*2+(i//4)%2+b)for a in(1,-1)for b in(1,-1)))for i in range(32)]
PM=tuple(100+6*(i//4)+5*(1<=i%4<=2)+8*(i<4)+(i//4>4)*(5*(i//4)-15)-3*(i%4%3<1)for i in range(32))
PK=tuple(180+8*(1<=i%4<=2)+4*(2<=i//4<=5)-3*(i%4%3<1)for i in range(32))
TT={};HI=[0]*1024;ND=[0];BD=50000;PC=[0]
def ev(R,S):
 s=0;t=0;n=0;x=R[0]|R[1]|R[2]|R[3]
 while x:
  y=x&-x;i=y.bit_length()-1;x^=y;n+=1
  if R[0]>>i&1:s+=PM[i];t+=100
  elif R[1]>>i&1:s+=PK[i];t+=180
  elif R[2]>>i&1:s-=PM[31-i];t-=100
  else:s-=PK[31-i];t-=180
 if n<14:s+=t*(14-n)//28
 return s if S==0 else-s
def J(R,S,P,K,H,W,V,O):
 o=R[0]|R[1]|R[2]|R[3];m,n=(2,3)if S==0 else(0,1);u,v=(0,1)if S==0 else(2,3);f=0
 for d in((0,1,2,3)if K else((0,1)if S==0 else(2,3))):
  x=NB[P][d]
  if x<0 or not(R[m]|R[n])>>x&1:continue
  l=NB[x][d]
  if l<0 or o>>l&1:continue
  f=1;Q=R[:];w=100+200*(R[n]>>x&1);e=~(1<<x)
  Q[m]&=e;Q[n]&=e;Q[v if K else u]&=~(1<<P)
  c=(not K)and((S==0 and l>27)or(S and l<4))
  Q[v if c or K else u]|=1<<l
  if c:O.append((H+(l,),W|(1<<x),V+w))
  else:J(Q,S,l,K,H+(l,),W|(1<<x),V+w,O)
 if not f and W:O.append((H,W,V))
def gen(R,S):
 O=[];X=R[0]|R[1]if S==0 else R[2]|R[3];kb=1 if S==0 else 3;x=X
 while x:
  y=x&-x;P=y.bit_length()-1;x^=y;J(R,S,P,bool(R[kb]>>P&1),(P,),0,0,O)
 if O:return O
 o=R[0]|R[1]|R[2]|R[3];x=X
 while x:
  y=x&-x;P=y.bit_length()-1;x^=y;K=bool(R[kb]>>P&1)
  for d in((0,1,2,3)if K else((0,1)if S==0 else(2,3))):
   l=NB[P][d]
   if l>=0 and not o>>l&1:O.append(((P,l),0,0))
 return O
def ap(R,S,M):
 H,W,V=M;Q=R[:];P=H[0];L=H[-1]
 K=bool(R[1 if S==0 else 3]>>P&1);c=(not K)and((S==0 and L>27)or(S and L<4))
 k1=1 if S==0 else 3;m1=0 if S==0 else 2;t=k1 if K or c else m1;u=k1 if K else m1
 Q[u]&=~(1<<P);Q[2 if S==0 else 0]&=~W;Q[3 if S==0 else 1]&=~W;Q[t]|=1<<L
 return Q
def qs(R,S,a,b):
 ND[0]+=1
 if ND[0]>BD:raise TimeoutError
 s=ev(R,S)
 if s>=b:return b
 if s>a:a=s
 ms=gen(R,S)
 if not ms:return-9999
 if not ms[0][1]:return a
 ms.sort(key=lambda m:-m[2])
 for m in ms:
  v=-qs(ap(R,S,m),1-S,-b,-a)
  if v>a:a=v
  if a>=b:break
 return a
def sr(R,S,d,a,b,p,c):
 ND[0]+=1
 if ND[0]>BD:raise TimeoutError
 if d<=0:return qs(R,S,a,b)
 k=(*R,S);e=TT.get(k);ao=a;bo=b
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>a:a=e[2]
  elif e[1]==2 and e[2]<b:b=e[2]
  if a>=b:return e[2]
 ms=gen(R,S)
 if not ms:return-9999+p
 tm=e[3]if e else None
 ms.sort(key=lambda m:10000+m[2]if m[1] else HI[m[0][0]*32+m[0][-1]],reverse=True)
 if tm and tm in ms:ms.remove(tm);ms.insert(0,tm)
 bs=-99999;bm=None;kb=1 if S==0 else 3
 for m in ms:
  c2=0 if m[1] else c+1
  if c2>=40:v=0
  else:
   P=m[0][0];L=m[0][-1]
   x=not(R[kb]>>P&1)and((S==0 and L>27)or(S and L<4))
   v=-sr(ap(R,S,m),1-S,d-1+x,-b,-a,p+1,c2)
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=b:
   if not m[1]:HI[m[0][0]*32+m[0][-1]]+=d*d
   break
 TT[k]=(d,0 if ao<bs<bo else(1 if bs>=bo else 2),bs,bm)
 return bs
def root(R,S,ms):
 if len(ms)==1:return ms[0]
 if len(TT)>199999:TT.clear()
 ND[0]=0;best=ms[0]
 try:
  for d in range(1,13):
   bs=-99999;bb=ms[0]
   for m in ms:
    c2=0 if m[1] else PC[0]+1
    v=0 if c2>=40 else-sr(ap(R,S,m),1-S,d-1,-99999,99999,1,c2)
    if v>bs:bs=v;bb=m
   best=bb;ms.remove(bb);ms.insert(0,bb)
 except TimeoutError:pass
 return best
def post(p,b):
 r=q.Request(E+p,data=j.dumps(b).encode())
 try:
  with q.urlopen(r)as x:return j.load(x)
 except Exception:return{}
while 1:
 g=post("/game",{})
 if g.get("status")!="your_move":break
 while g.get("status")=="your_move":
  t=g["position"].split();R=[0,0,0,0]
  for i,ch in enumerate(t[0]):
   if ch!='.':R["bBwW".index(ch)]|=1<<i
  S=0 if t[1]=='b' else 1
  PC[0]=int(t[2])if len(t)>2 else 0
  lm=gen(R,S)
  if not lm:post("/resign",{"game":g["game"]});break
  bm=root(R,S,lm[:])
  for m in[bm]+lm:
   h=post("/move",{"game":g["game"],"move":"".join(F[(i%4)*2+(i//4)%2]+str(i//4+1)for i in m[0])})
   if h.get("status"):g=h;break
  else:post("/resign",{"game":g["game"]});break
