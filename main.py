import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
def post(p,b):
 r=u.Request(U+p,data=json.dumps(b).encode())
 try:
  with u.urlopen(r,timeout=9) as x:return json.load(x)
 except Exception:return{"status":"error"}
def q(r,f):return r*4+(f-r%2)//2 if 0<=r<8 and 0<=f<8 and(r+f)%2==0 else -1
N=[];V=(0,100,170,-100,-170);P=[];K=[]
for i in range(32):
 r=i//4;f=i%4*2+r%2;N.append(tuple((q(r+a,f+b),q(r+2*a,f+2*b)) for a,b in((-1,-1),(-1,1),(1,-1),(1,1))));P.append(r*3+(2 if f in(3,4) else 1 if f in(2,5) else 0));K.append((14-abs(2*f-7)-abs(2*r-7))//2)
def ev(b):
 t=0
 for i,p in enumerate(b):
  if p:t+=V[p]+(P[i] if p==1 else K[i] if p==2 else -P[31-i] if p==3 else -K[31-i])
 return t
def cr(p,s,a):return 1 if p%2 and(a//4==7 if s>0 else a//4==0) else 0
def jmp(b,s,i,p,pa,ca,o):
 f=0
 for d in range(4) if p%2==0 else((2,3) if s>0 else(0,1)):
  a,l=N[i][d]
  if a>=0 and l>=0 and b[l]==0 and b[a] and(b[a]<3)!=(s>0):
   f=1;v=b[a];b[a]=0;b[i]=0;b[l]=p
   if cr(p,s,l):b[l]=p+1;o.append((tuple(pa+[l]),tuple(ca+[(a,v)]),1))
   else:jmp(b,s,l,p,pa+[l],ca+[(a,v)],o)
   b[l]=0;b[a]=v;b[i]=p
 if not f and ca:o.append((tuple(pa),tuple(ca),0))
def gen(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and(p<3)==(s>0):jmp(b,s,i,p,[i],[],o)
 if o:return o
 for i,p in enumerate(b):
  if p and(p<3)==(s>0):
   for d in range(4) if p%2==0 else((2,3) if s>0 else(0,1)):
    a,l=N[i][d]
    if a>=0 and b[a]==0:o.append(((i,a),(),cr(p,s,a)))
 return o
def ap(b,m,p):
 pa,ca,cr=m;b[pa[0]]=0
 for c,v in ca:b[c]=0
 b[pa[-1]]=p+1 if cr else p
def un(b,m,p):
 pa,ca,cr=m;b[pa[-1]]=0
 for c,v in ca:b[c]=v
 b[pa[0]]=p
M=10000;TT={};HS=[0]*1024;C=[0];BD=[3000]
class A(Exception):pass
def qs(b,s,al,be,pl,nc):
 C[0]+=1
 if C[0]>BD[0]:raise A
 if nc>=40:return 0
 st=s*ev(b)
 if st>=be:return be
 if st>al:al=st
 ms=gen(b,s)
 if not ms:return -M+pl
 if not ms[0][1]:return al
 for m in ms:
  p=b[m[0][0]];ap(b,m,p);v=-qs(b,-s,-be,-al,pl+1,0);un(b,m,p)
  if v>al:al=v
  if al>=be:return be
 return al
def sr(b,s,d,al,be,pl,nc):
 C[0]+=1
 if C[0]>BD[0]:raise A
 if nc>=40:return 0
 if d<=0:return qs(b,s,al,be,pl,nc)
 k=(bytes(b),s);e=TT.get(k)
 if e and e[0]>=d and(e[2]==0 or(e[2]==1 and e[1]>=be)or(e[2]==2 and e[1]<=al)):return e[1]
 ms=gen(b,s)
 if not ms:return -M+pl
 ao=al;bv=-M;bm=ms[0]
 ms.sort(key=lambda m:sum(2-x%2 for _,x in m[1])*1000+HS[m[0][0]*32+m[0][-1]]+(1000000 if e and m==e[3] else 0),reverse=True)
 for m in ms:
  pa,ca,cr=m;p=b[pa[0]];ap(b,m,p);v=-sr(b,-s,d-1,-be,-al,pl+1,0 if ca else nc+1);un(b,m,p)
  if v>bv:bv=v;bm=m
  if v>al:al=v
  if al>=be:
   if not ca:HS[pa[0]*32+pa[-1]]+=d*d
   break
 if len(TT)>150000:TT.clear()
 TT[k]=(d,bv,0 if bv>ao and bv<be else 1 if bv>=be else 2,bm)
 return bv
def sn(n):
 r=int(n[1])-1;return r*4+((ord(n[0])-97)-(r%2))//2
def cv(m,b):
 pa=[sn(m[i:i+2]) for i in range(0,len(m),2)];ca=[]
 for a,c in zip(pa,pa[1:]):
  if abs(a//4-c//4)==2:
   j=next(x for x,y in N[a] if y==c);ca.append((j,b[j]))
 p=b[pa[0]];s=1 if p<3 else -1
 return(tuple(pa),tuple(ca),cr(p,s,pa[-1]))
def ch(g):
 f=g["position"].split();b=[0]*32
 for i,c in enumerate(f[0]):b[i]="bBwW".find(c)+1
 s=1 if f[1]=="b" else -1;nc=int(f[2]);lg=g["legal_moves"]
 if len(lg)==1:return lg[0]
 C[0]=0;BD[0]=28000;mv=[(m,cv(m,b)) for m in lg];best=lg[0];sc={m:-M for m,_ in mv}
 for d in range(1,64):
  try:
   mv.sort(key=lambda t:-sc[t[0]]);al=-M
   for m,mo in mv:
    p=b[mo[0][0]];ap(b,mo,p);v=-sr(b,-s,d-1,-M,-al,1,0 if mo[1] else nc+1);un(b,mo,p);sc[m]=v
    if v>al:al=v;best=m
  except A:break
 return best
def main():
 e=0
 while True:
  g=post("/game",{})
  if g.get("status")=="done":break
  if g.get("status")=="error" and(e:=e+1)>9:break
  while g.get("status")=="your_move":
   lg=g.get("legal_moves") or []
   if not lg:break
   try:mv=ch(g)
   except Exception:mv=lg[0]
   r=post("/move",{"game":g["game"],"move":mv})
   if r.get("status")=="error" and lg:r=post("/move",{"game":g["game"],"move":lg[0]})
   if r.get("status")=="error":break
   g=r
main()
