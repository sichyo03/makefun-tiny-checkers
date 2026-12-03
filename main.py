import json,os,urllib.request as ur
BUD=24000;I=10**9
VA=(0,100,200,100,200)
AD=(0,0,2,4,7,11,16,0)
R=range(32);Q=R[:4]
sf=lambda s:(s*2%8+(s//4&1),s//4)
FW=((2,3),Q,(0,1),Q)
STM=[];JPM=[]
for s in R:
 f,r=sf(s);st=[[]for _ in Q];jp=[[]for _ in Q]
 for d in Q:
  df,dr=d%2*2-1,d//2*2-1;f1,r1=f+df,r+dr
  if 8>f1>=0<=r1<8:
   n=r1*4+f1//2;f2,r2=f1+df,r1+dr
   for i in Q:
    if d in FW[i]:
     st[i].append(n)
     if 8>f2>=0<=r2<8:jp[i].append((n,r2*4+f2//2))
 STM+=st,;JPM+=jp,
EV=[[0]*32 for _ in R[:5]]
for p in R[1:5]:
 for s in R:
  f,r=sf(s)
  if not p%2:v=3*min(f,7-f,r,7-r)-6
  else:
   rr=r if p==1 else 7-r
   v=AD[rr]+(3 if 2<=f<=5 else -1 if f%7==0 else 0)
   if rr==0:v+=8 if f%6==(p-1)//2 else 4
  EV[p][s]=(VA[p]+v)*(1-2*(p>2))
def jf(b,s,p,pa,md,out):
 more=0
 for mid,land in JPM[s][p-1]:
  q=b[mid]
  if q and(q>2)!=(p>2)and not b[land]:
   more=1
   b[s],b[mid],b[land]=0,0,p
   if p%2 and land%28<4:out.append((pa+(land,),1,md+(mid,)))
   else:jf(b,land,p,pa+(land,),md+(mid,),out)
   b[s],b[mid],b[land]=p,q,0
 if not more:out.append((pa,1,md))
def moves(b,sd,co=0):
 caps=[];out=[]
 for s in R:
  p=b[s]
  if p and(p>2)==sd:
   for mid,land in JPM[s][p-1]:
    q=b[mid]
    if q and(q>2)!=sd and not b[land]:
     b[s],b[mid],b[land]=0,0,p
     if p%2 and land%28<4:caps.append(((s,land),1,(mid,)))
     else:jf(b,land,p,(s,land),(mid,),caps)
     b[s],b[mid],b[land]=p,q,0
   if not(caps or co and out):
    for nb in STM[s][p-1]:
     if not b[nb]:
      out.append(((s,nb),0,()))
      if co:break
 return caps or out
def make(b,m):
 pa,cap,md=m;p=b[pa[0]];b[pa[0]]=0
 tk=[b[s]for s in md]
 for s in md:b[s]=0
 e=pa[-1];b[e]=p+(p%2 and e%28<4)
 return tk,p
def un(b,m,u):
 tk,p=u;pa,cap,md=m
 b[pa[-1]]=0;b[pa[0]]=p
 for s,q in zip(md,tk):b[s]=q
txt=lambda m:"".join(chr(97+sf(s)[0])+str(sf(s)[1]+1)for s in m[0])
def ev(b,sd):
 s=n=0
 for i in R:
  p=b[i]
  if p:n+=1;s+=EV[p][i]
 if sd:s=-s
 return s+s*(24-n)//96
N=[0];TT={};KI={};HI={}
class Stop(Exception):pass
def od(b,ms,ttm,pl):
 kk=KI.get(pl,());hg=HI.get
 def sc(m):
  if m==ttm:return I
  x,e=m[0][0],m[0][-1];p=b[x];h=x*32+e;v=hg(h,0)
  if m[1]:v+=100000+sum(VA[b[s]]for s in m[2])
  if p%2 and e%28<4:v+=50000
  if h in kk:v+=40000
  return v
 ms.sort(key=sc,reverse=1);return ms
def sr(b,sd,q,d,a,be,pl):
 N[0]+=1
 if N[0]>BUD:raise Stop
 if q>=40:return 0
 key=(bytes(b),sd,q);t=TT.get(key);ttm=None
 if t:
  td,ts,tf,ttm=t
  if td>=d:
   if tf==0:return ts
   if tf==1 and ts>=be or tf==2 and ts<=a:return ts
 ms=moves(b,sd,d<=0)
 if not ms:return-100000+pl
 if d<=0 and not ms[0][1]:return ev(b,sd)
 a0=a;bt=-I;bm=ms[0];nd=d-(d>0);nq=q+1
 for m in(od(b,ms,ttm,pl) if len(ms)>1 else ms):
  if m[1]:
   u=make(b,m);v=-sr(b,sd^1,0,nd,-be,-a,pl+1);un(b,m,u)
  else:
   x,e=m[0];p=b[x];b[x]=0;b[e]=p+(p%2 and e%28<4)
   v=-sr(b,sd^1,nq,nd,-be,-a,pl+1);b[e]=0;b[x]=p
  if v>bt:
   bt,bm=v,m
   if v>a:
    a=v
    if a>=be:
     if not m[1]:
      k=KI.setdefault(pl,[]);h=x*32+e
      if h not in k:k.insert(0,h);del k[2:]
      HI[h]=HI.get(h,0)+d*d
     break
 if -99000<bt<99000:TT[key]=(d,bt,2 if bt<=a0 else 1 if bt>=be else 0,bm)
 return bt
def choose(pos,lg):
 w=pos.split();b=list(map(".bBwW".index,w[0]))
 sd=w[1]>"b";q=int(w[2])
 if len(lg)==1:return lg[0]
 ms=moves(b,sd)
 if len(ms)==1:return txt(ms[0])
 TT.clear();KI.clear();HI.clear();N[0]=0
 bt,bs=ms[0],0
 try:
  for dp in range(1,64):
   a=-I;cur=None;cs=-I
   for m in od(b,ms[:],(None,bt)[dp>1],0):
    u=make(b,m)
    v=-sr(b,sd^1,0 if m[1] else q+1,dp-1,-I,-a,1)
    un(b,m,u)
    if v>cs:cs,cur=v,m
    if v>a:a=v
   bt,bs=cur,cs
   if N[0]>BUD:break
 except Stop:pass
 return None if bs<-50000 else txt(bt)
def po(p,b):
 with ur.urlopen(ur.Request(os.getenv("MAKEFUN_ENV_URL")+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"}))as r:return json.load(r)
if __name__=="__main__":
 while 1:
  g=po("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   mv=choose(g["position"],g["legal_moves"]);n=g["game"]
   g=po("/resign",{"game":n})if not mv else po("/move",{"game":n,"move":mv})
