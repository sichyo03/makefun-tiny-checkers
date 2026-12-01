# Tiny checkers engine (MIT): negamax AB + TT + quiescence, fixed nodes, deterministic.
import json,os,urllib.request as ur
BUD=20000
VA=(0,100,200,100,200)
AD=(0,0,2,4,7,11,16,0)
R=range(32)
sf=lambda s:((s%4)*2+((s//4)&1),s//4)
ST=[];JP=[]
for s in R:
 f,r=sf(s);st=[];jp=[]
 for d,(df,dr) in enumerate(((-1,-1),(1,-1),(-1,1),(1,1))):
  f1,r1=f+df,r+dr
  if 0<=f1<8 and 0<=r1<8:
   st.append((d,r1*4+f1//2))
   f2,r2=f+2*df,r+2*dr
   if 0<=f2<8 and 0<=r2<8:jp.append((d,r1*4+f1//2,r2*4+f2//2))
 ST.append(st);JP.append(jp)
EV=[[0]*32 for _ in range(5)]
for p in (1,2,3,4):
 for s in R:
  f,r=sf(s)
  if p in (2,4):v=3*min(f,7-f,r,7-r)-6
  else:
   rr=r if p==1 else 7-r
   v=AD[rr]+(3 if 2<=f<=5 else -1 if f in (0,7) else 0)
   if rr==0:v+=8 if f in ((0,6) if p==1 else (1,7)) else 4
  EV[p][s]=VA[p]+v
FW=((2,3),(0,1,2,3),(0,1),(0,1,2,3))
def jf(b,s,p,sd,pa,md,out):
 more=0
 for d,mid,land in JP[s]:
  if d not in FW[p-1]:continue
  q=b[mid]
  if q and (q-1)//2!=sd and not b[land]:
   more=1
   b[s]=0;b[mid]=0;b[land]=p
   if (p==1 and land>=28) or (p==3 and land<4):out.append((pa+(land,),1,md+(mid,)))
   else:jf(b,land,p,sd,pa+(land,),md+(mid,),out)
   b[s]=p;b[mid]=q;b[land]=0
 if not more and md:out.append((pa,1,md))
def moves(b,sd):
 own=(1+2*sd,2+2*sd);caps=[];out=[]
 for s in R:
  p=b[s]
  if p in own:
   jf(b,s,p,sd,(s,),(),caps)
   for d,nb in ST[s]:
    if d in FW[p-1] and not b[nb]:out.append(((s,nb),0,()))
 return caps or out
def make(b,m):
 pa,cap,md=m;p=b[pa[0]];b[pa[0]]=0
 tk=[b[s] for s in md]
 for s in md:b[s]=0
 e=pa[-1];b[e]=2 if p==1 and e>=28 else 4 if p==3 and e<4 else p
 return tk,p
def un(b,m,u):
 tk,p=u;pa,cap,md=m
 b[pa[-1]]=0;b[pa[0]]=p
 for s,q in zip(md,tk):b[s]=q
def txt(m):
 return "".join("abcdefgh"[sf(s)[0]]+str(sf(s)[1]+1) for s in m[0])
def ev(b,sd):
 s=n=0
 for i in R:
  p=b[i]
  if p:n+=1;s+=EV[p][i] if (p-1)//2==sd else -EV[p][i]
 return s+s*(24-n)//96
N=[0];TT={};KI={};HI={}
class Stop(Exception):pass
def od(b,ms,ttm,ply):
 def sc(m):
  if m==ttm:return 10**9
  v=HI.get((m[0][0],m[0][-1]),0)
  if m[1]:v+=100000+sum(VA[b[s]] for s in m[2])
  p,e=b[m[0][0]],m[0][-1]
  if (p==1 and e>=28) or (p==3 and e<4):v+=50000
  if m in KI.get(ply,()):v+=40000
  return v
 ms.sort(key=sc,reverse=True);return ms
def sr(b,sd,q,d,a,be,ply):
 N[0]+=1
 if N[0]>BUD:raise Stop
 if q>=40:return 0
 key=(bytes(b),sd,q);t=TT.get(key);ttm=None
 if t:
  td,ts,tf,ttm=t
  if td>=d:
   if tf==0:return ts
   if tf==1 and ts>=be or tf==2 and ts<=a:return ts
 ms=moves(b,sd)
 if not ms:return -100000+ply
 if d<=0 and not ms[0][1]:return ev(b,sd)
 a0=a;best=-10**9;bm=ms[0]
 for m in od(b,ms,ttm,ply):
  u=make(b,m)
  v=-sr(b,sd^1,0 if m[1] else q+1,d-1 if d>0 else 0,-be,-a,ply+1)
  un(b,m,u)
  if v>best:
   best,bm=v,m
   if v>a:
    a=v
    if a>=be:
     if not m[1]:
      k=KI.setdefault(ply,[])
      if m not in k:k.insert(0,m);del k[2:]
      h=(m[0][0],m[0][-1]);HI[h]=HI.get(h,0)+d*d
     break
 if -99000<best<99000:TT[key]=(d,best,2 if best<=a0 else 1 if best>=be else 0,bm) # no mates in TT
 return best
def choose(pos,legal):
 w=pos.split();b=[".bBwW".index(c) for c in w[0]]
 sd=w[1]!="b";q=int(w[2])
 if len(legal)==1:return legal[0]
 ms=moves(b,sd)
 if len(ms)==1:return txt(ms[0])
 TT.clear();KI.clear();HI.clear();N[0]=0
 best,bs=ms[0],0
 try:
  for dp in range(1,64):
   a=-10**9;cur=None;cs=-10**9
   for m in od(b,ms[:],best if dp>1 else None,0):
    u=make(b,m)
    v=-sr(b,sd^1,0 if m[1] else q+1,dp-1,-10**9,-a,1)
    un(b,m,u)
    if v>cs:cs,cur=v,m
    if v>a:a=v
   best,bs=cur,cs
   if N[0]>BUD:break
 except Stop:pass
 return None if bs<-50000 else txt(best)
def po(path,body):
 req=ur.Request(os.environ["MAKEFUN_ENV_URL"]+path,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 with ur.urlopen(req) as r:return json.load(r)
if __name__=="__main__":
 while True:
  g=po("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   mv=choose(g["position"],g["legal_moves"]);n=g["game"]
   g=po("/resign",{"game":n}) if mv is None else po("/move",{"game":n,"move":mv})
