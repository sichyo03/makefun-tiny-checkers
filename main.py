import json,os,sys,urllib.request as R
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
MATE=100000;BUD=20000;Z=range(32)
S=[];J=[];PM=[];PK=[];ADV=(0,1,3,6,10,15,21,0)
for q in Z:
 r,f=q//4,(q%4)*2+q//4%2;s=[];j=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r1,f1=r+dr,f+df
  s.append(r1*4+f1//2 if 0<=r1<8 and 0<=f1<8 else-1)
  r2,f2=r1+dr,f1+df
  j.append(r2*4+f2//2 if 0<=r2<8 and 0<=f2<8 else-1)
 S.append(s);J.append(j)
 m=ADV[r]+3*(2<=r<=5 and 2<=f<=5)-(f in(0,7))
 if r==0:m+=8 if f in(2,6) else 4 if f==4 else 0
 PM.append(m);PK.append(3*(min(f,7-f)+min(r,7-r))-6)
VAL=(0,100,200,100,200)
def jmp(b,sd,ds,p,sq,path,cap,caps):
 any=False
 for d in ds:
  l=J[sq][d];m=S[sq][d]
  if l<0 or b[l]or not b[m]or(b[m]-1)//2==sd:continue
  any=True;t=b[m];b[m]=0;path.append(l);cap.append(m)
  if p%2==1 and(l>27 or l<4):caps.append((tuple(path),tuple(cap),True))
  else:jmp(b,sd,ds,p,l,path,cap,caps)
  cap.pop();path.pop();b[m]=t
 if not any and cap:caps.append((tuple(path),tuple(cap),False))
def moves(b,sd):
 caps=[];steps=[]
 for q in Z:
  p=b[q]
  if not p or(p-1)//2!=sd:continue
  ds=range(4)if p%2==0 else range(sd*2,sd*2+2)
  b[q]=0;jmp(b,sd,ds,p,q,[q],[],caps);b[q]=p
  if caps:continue
  for d in ds:
   t=S[q][d]
   if t>=0 and not b[t]:steps.append(((q,t),(),p%2==1 and(t>27 or t<4)))
 return caps or steps
def make(b,m):
 path,cap,cr=m;p=b[path[0]];tk=[]
 for c in cap:tk.append(b[c]);b[c]=0
 b[path[0]]=0;b[path[-1]]=p+1 if cr else p
 return tk
def unmake(b,m,tk):
 path,cap,cr=m;p=b[path[-1]]
 b[path[-1]]=0;b[path[0]]=p-1 if cr else p
 for c,t in zip(cap,tk):b[c]=t
def ev(b,sd):
 s=n=0
 for q,p in enumerate(b):
  if p:s+=(VAL[p]+(PM[q]if p==1 else PM[31-q]if p==3 else PK[q]))*(1 if p<3 else-1);n+=1
 s+=s*(24-n)//96
 return-s if sd else s
TT={};HIST={};KILL=[[None,None]for _ in range(80)];N=[0]
def search(b,sd,dp,al,be,ply,qt):
 N[0]+=1
 if N[0]>BUD:raise TimeoutError
 if qt>=40:return 0
 ms=moves(b,sd)
 if not ms:return-MATE+ply
 if dp<=0 and not ms[0][1]:return ev(b,sd)
 key=(bytes(b),sd,qt);e=TT.get(key);ttm=None
 if e:
  ttm=e[3]
  if e[0]>=dp:
   if e[2]==0:return e[1]
   if e[2]==1:al=max(al,e[1])
   else:be=min(be,e[1])
   if al>=be:return e[1]
 def sc(m):
  v=HIST.get((m[0][0],m[0][-1]),0)
  if m==ttm:v+=1<<28
  if m[1]:v+=1<<20+sum(VAL[b[c]]for c in m[1])
  if m[2]:v+=1<<16
  if m in KILL[ply]:v+=1<<18
  return v
 ms.sort(key=sc,reverse=True)
 best=-MATE-1;bm=ms[0];a0=al
 for m in ms:
  tk=make(b,m)
  s=-search(b,sd^1,dp-1 if dp else 0,-be,-al,ply+1,0 if m[1]else qt+1)
  unmake(b,m,tk)
  if s>best:best,bm=s,m
  if s>al:al=s
  if al>=be:
   if not m[1]:
    k=KILL[ply]
    if m!=k[0]:k[1]=k[0];k[0]=m
    h=(m[0][0],m[0][-1]);HIST[h]=HIST.get(h,0)+dp*dp
   break
 TT[key]=(dp,best,0 if a0<best<be else 1 if best>=be else 2,bm)
 return best
def txt(m):return"".join("abcdefgh"[(q%4)*2+q//4%2]+str(q//4+1)for q in m[0])
def choose(pos,lg):
 w=pos.split();b=[".bBwW".index(c)for c in w[0]];sd=0 if w[1]=="b"else 1;qt=int(w[2])
 ms=moves(b,sd)
 if not ms:return lg[0]
 if len(ms)==1:return txt(ms[0])
 TT.clear();HIST.clear();KILL[:]=[[None,None]for _ in range(80)]
 N[0]=0;best=ms[0];bs=0
 for dp in range(1,16):
  try:
   al=-MATE-1;cb=best;cs=-MATE-1
   ms.sort(key=lambda m:m!=best)
   for m in ms:
    tk=make(b,m)
    s=-search(b,sd^1,dp-1,-MATE-1,-al,1,0 if m[1]else qt+1)
    unmake(b,m,tk)
    if s>cs:cs,cb=s,m
    if s>al:al=s
   best,bs=cb,cs
   if bs>MATE-1000:break
  except TimeoutError:break
 if bs<-50000:return None
 t=txt(best)
 return t if t in lg else lg[0]
def post(p,bd):
 req=R.Request(U+p,data=json.dumps(bd).encode())
 return json.load(R.urlopen(req))
def main():
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   try:mv=choose(g["position"],g["legal_moves"])
   except Exception:mv=g["legal_moves"][0]
   if mv is None:g=post("/resign",{"game":g["game"]})
   else:g=post("/move",{"game":g["game"],"move":mv})
  print(g['game'],g['outcome'],g['reason'],file=sys.stderr)
 print(g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
if __name__=="__main__":main()
