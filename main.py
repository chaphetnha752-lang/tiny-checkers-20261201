import sys,os,json,urllib.request as u
# checkers v3: deterministic, 30k nodes/move.
D={'.':0,'b':1,'B':2,'w':-1,'W':-2}
N=[];J=[]
for n in range(32):
 r=n//4;c=2*(n%4)+(r%2==0);a=[];d=[]
 for e,f in((-1,-1),(-1,1),(1,-1),(1,1)):
  x,y=r+e,c+f
  if 0<=x<8 and 0<=y<8:
   m=x*4+y//2;a.append((m,e));x+=e;y+=f
   if 0<=x<8 and 0<=y<8:d.append((m,x*4+y//2,e))
 N.append(a);J.append(d)
E=[[0]*32 for _ in range(5)]
for n in range(32):
 r=n//4;c=2*(n%4)+(r%2==0);t=int(4-abs(c-3.5));g=4 if c in(0,7)else 0
 E[3][n]=100+(7-r)*6+t+g+(8 if r==7 else 0);E[1][n]=-(100+r*6+t+g+(8 if r==0 else 0));k=250+int(6-(abs(r-3.5)+abs(c-3.5)));E[4][n]=k;E[0][n]=-k
def S(n):return chr(97+2*(n%4)+((n//4)%2==0))+str(8-n//4)
def C(b,s,n,h,t,o):
 p=b[n];q=0
 for m,l,e in J[n]:
  v=b[m]
  if v and v*s<0 and not b[l] and(abs(p)==2 or e==-s):
   q=1;b[n]=0;b[l]=p;b[m]=0
   if(p==1 and l<4)or(p==-1 and l>=28):o.append((h+(l,),t+(m,)))
   else:C(b,s,l,h+(l,),t+(m,),o)
   b[n]=p;b[l]=0;b[m]=v
 if not q and t:o.append((h,t))
def G(b,s,z=0):
 o=[]
 for n,p in enumerate(b):
  if p*s>0:C(b,s,n,(n,),(),o)
 if o or z:return o
 for n,p in enumerate(b):
  if p*s>0:
   for m,e in N[n]:
    if not b[m] and(abs(p)==2 or e==-s):o.append(((n,m),()))
 return o
def A(b,m):
 h,t=m;q=b[h[0]];v=[b[x] for x in t];b[h[0]]=0
 for x in t:b[x]=0
 p=q;e=h[-1]
 if p==1 and e<4:p=2
 if p==-1 and e>=28:p=-2
 b[e]=p;return q,v
def U(b,m,q,v):
 h,t=m;b[h[-1]]=0;b[h[0]]=q
 for x,y in zip(t,v):b[x]=y
def V(b):
 t=0;c=0
 for n,p in enumerate(b):
  if p:t+=E[p+2][n];c+=1
 return t*3 if c<9 else t
T={};I=[0]*1024;W=[0]*40;n=0;K=30000
class X(Exception):pass
def Y():
 global n;n+=1
 if n>K:raise X()
def O(m):m.sort(key=lambda x:(-len(x[1]),-I[x[0][0]*32+x[0][-1]]))
def Q(b,s,a,z,d):
 Y();w=s*V(b)
 if w>=z:return z
 if w>a:a=w
 if d>40:return a
 for m in G(b,s,1):
  q,v=A(b,m);c=-Q(b,-s,-z,-a,d+1);U(b,m,q,v)
  if c>a:a=c
  if a>=z:break
 return a
def F(b,s,d,a,z,p):
 Y()
 if d<=0:return Q(b,s,a,z,0)
 k=(tuple(b),s);t=T.get(k);m=G(b,s)
 if not m:return -100000+p
 if t and t[0]>=d:
  _,c,f,_=t
  if f==0:return c
  if f==1 and c>=z:return c
  if f==-1 and c<=a:return c
 if t and t[3] in m:m.remove(t[3]);m.insert(0,t[3])
 if W[p] in m:m.remove(W[p]);m.insert(0,W[p])
 O(m);r=-1e9;y=m[0];o=a
 for mv in m:
  q,v=A(b,mv);c=-F(b,-s,d-1,-z,-a,p+1)if mv==m[0]else-F(b,-s,d-1,-a-1,-a,p+1)
  if mv!=m[0]and a<c<z:c=-F(b,-s,d-1,-z,-c,p+1)
  U(b,mv,q,v)
  if c>r:r,y=c,mv
  if r>a:a=r
  if a>=z:I[mv[0][0]*32+mv[0][-1]]+=d;W[p]=mv;break
 T[k]=(d,r,0 if r>o and r<z else(1 if r>=z else -1),y);return r
def B(b,s):
 global n;n=0;T.clear();I[:]=[0]*1024;W[:]=[0]*40;w=b[:];m=G(b,s)
 if not m:return None
 if len(m)==1:return m[0]
 r=m[0]
 try:
  for d in range(1,40):
   a=-1e9;z=1e9;c=-1e9;y=m[0];o=list(m);t=T.get((tuple(b),s))
   if t and t[3] in o:o.remove(t[3]);o.insert(0,t[3])
   O(o)
   for mv in o:
    q,v=A(b,mv);e=-F(b,-s,d-1,-z,-a,1);U(b,mv,q,v)
    if e>c:c,y=e,mv
    if c>a:a=c
   r=y
   if c>90000:break
 except X:pass
 finally:b[:]=w
 return r
def P(p,d):
 q=u.Request(H+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'},method='POST')
 return json.load(u.urlopen(q,timeout=120))
if __name__=='__main__':
 H=os.environ.get('MAKEFUN_ENV_URL','').rstrip('/')
 if H:
  g=P('/game',{})
  while g.get('status')!='done':
   if g.get('status')=='your_move':
    p=g['position'];b=[0]*32
    for e,ch in enumerate(p[:32]):b[31-e]=D[ch]
    s=1 if p.split()[1]=='b' else -1;m=B(b,s);v=''.join(map(S,m[0]))if m else''
    L=g.get('legal_moves')or[]
    if v not in L:v=L[0]if L else''
    g=P('/move',{'game':g['game'],'move':v})if v else P('/game',{})
   else:g=P('/game',{})
 else:
  b=[-1]*12+[0]*8+[1]*12;s=1
  for l in sys.stdin:
   w=l.split()
   if not w:continue
   if w[0]=='position'and len(w)>1:
    b=[0]*32
    for e,ch in enumerate(w[1][:32]):b[31-e]=D[ch]
    if len(w)>2:s=1 if w[2] in('b','black','1')else -1
   elif w[0]=='go':
    m=B(b,s);print(''.join(map(S,m[0]))if m else'none',flush=True)
    if m:A(b,m);s=-s
