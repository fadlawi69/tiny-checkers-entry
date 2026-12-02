import os,json,urllib.request
INF=10**9
ADV=[0,0,2,4,7,11,16,0]
G=[0,8,4,8]
D=[(1,-1),(1,1),(-1,-1),(-1,1)]
ST=[[] for _ in range(32)]
JP=[[] for _ in range(32)]
for i in range(32):
 r=i//4;f=2*(i%4)+(r&1)
 for dr,df in D:
  a=r+dr;b=f+df
  if 0<=a<8 and 0<=b<8:
   ST[i].append((a*4+b//2,dr))
   c=r+2*dr;d=f+2*df
   if 0<=c<8 and 0<=d<8:JP[i].append((c*4+d//2,a*4+b//2,dr))
def jp(b,i,p,s,pa,ca,o):
 f=0
 for j,m,dr in JP[i]:
  if b[m]*s<0 and not b[j] and (abs(p)==2 or dr==s):
   f=1;q=b[m];b[m]=0;b[i]=0;b[j]=p
   if abs(p)==1 and j//4==(7 if s>0 else 0):o.append((pa+(j,),ca+(m,)))
   else:jp(b,j,p,s,pa+(j,),ca+(m,),o)
   b[m]=q;b[i]=p;b[j]=0
 if not f and ca:o.append((pa,ca))
def gen(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:jp(b,i,p,s,(i,),(),c)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for j,dr in ST[i]:
    if not b[j] and (abs(p)==2 or dr==s):m.append(((i,j),()))
 return m
def mk(b,mv,s):
 pa,ca=mv;o=b[pa[0]];b[pa[0]]=0;vs=[]
 for c in ca:vs.append(b[c]);b[c]=0
 p=o
 if abs(o)==1 and pa[-1]//4==(7 if s>0 else 0):p=2*s
 b[pa[-1]]=p
 return o,vs
def un(b,mv,u):
 pa,ca=mv;o,vs=u;b[pa[-1]]=0
 for c,v in zip(ca,vs):b[c]=v
 b[pa[0]]=o
def ev(b):
 mt=ps=n=0
 for i,p in enumerate(b):
  if p:
   n+=1;r=i//4;f=2*(i%4)+(r&1);g=1 if p>0 else -1
   if abs(p)==1:
    mt+=100*g;ps+=ADV[r if p>0 else 7-r]*g
    if 2<=f<=5 and 2<=r<=5:ps+=3*g
    if f==0 or f==7:ps-=g
    if r==(0 if p>0 else 7):ps+=G[(i%4+(p<0))%4]*g
   else:
    mt+=165*g;ps+=(3*(min(f,7-f)+min(r,7-r))-6)*g
 return mt+ps+mt*(24-n)//96
TT={};N=[0];CAP=7500;DEP=[1]
class AB(Exception):pass
def sr(b,d,a,be,s):
 N[0]+=1
 if N[0]>CAP:raise AB
 k=(tuple(b),s);e=TT.get(k);bm=None
 if e:
  bm=e[3]
  if e[0]>=d:
   if e[1]==0:return e[2]
   if e[1]==1:a=max(a,e[2])
   else:be=min(be,e[2])
   if a>=be:return e[2]
 ms=gen(b,s)
 if not ms:return -100000+DEP[0]-d
 if d<=0 and not any(c for _,c in ms):return s*ev(b)
 a0=a;bv=-INF
 ms.sort(key=lambda m:(m!=bm,-sum(abs(b[c]) for c in m[1]),-(abs(b[m[0][0]])==1 and m[0][-1]//4==(7 if s>0 else 0))))
 for mv in ms:
  u=mk(b,mv,s);v=-sr(b,d-1 if d>0 else 0,-be,-a,-s);un(b,mv,u)
  if v>bv:bv=v;bm=mv
  if bv>a:a=bv
  if a>=be:break
 TT[k]=(d,0 if a0<bv<be else 1 if bv>=be else 2,bv,bm)
 return bv
def ch(b,s):
 ms=gen(b,s)
 if len(ms)==1:return ms[0]
 bm=ms[0]
 for d in range(1,40):
  N[0]=0;DEP[0]=d;sv=b[:]
  try:sr(b,d,-INF,INF,s)
  except AB:
   b[:]=sv;break
  e=TT.get((tuple(b),s))
  if e:bm=e[3]
 return bm
def nm(i):
 r=i//4;f=2*(i%4)+(r&1);return chr(97+f)+str(r+1)
U=os.environ.get('MAKEFUN_ENV_URL','http://127.0.0.1:8080')
def rq(p,o):
 q=urllib.request.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 with urllib.request.urlopen(q) as r:return json.load(r)
def main():
 while 1:
  g=rq('/game',{})
  if g.get('status')=='done':return
  if g.get('status')!='your_move':continue
  lg=g.get('legal_moves') or []
  if not lg:
   rq('/resign',{'game':g['game']});continue
  if len(lg)==1:
   rq('/move',{'game':g['game'],'move':lg[0]});continue
  bd=[0]*32;pp=g['position'].split();mp={'.':0,'b':1,'B':2,'w':-1,'W':-2}
  for i,t in enumerate(pp[0]):bd[i]=mp.get(t,0)
  s=1 if pp[1]=='b' else -1
  mv=ch(bd,s);st=''.join(nm(x) for x in mv[0])
  if st not in lg:st=next((m for m in lg if m[:2]==st[:2] and m[-2:]==st[-2:]),lg[0])
  rq('/move',{'game':g['game'],'move':st})
if __name__=='__main__':main()
