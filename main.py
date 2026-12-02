import os,json,time,urllib.request as U
B=os.environ['MAKEFUN_ENV_URL'].rstrip('/')
def post(p,b):
 r=U.urlopen(B+p,data=json.dumps(b).encode(),timeout=10);return json.load(r)
A=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
N=[None]*32
for n in range(32):N[n]='abcdefgh'[(n%4)*2+(n//4)%2]+str(n//4+1)
I={N[i]:i for i in range(32)}
C2={}
for n in range(32):C2[(ord(N[n][0])-97,int(N[n][1])-1)]=n
for n in range(32):
 f,r=ord(N[n][0])-97,int(N[n][1])-1
 for di,(df,dr) in enumerate(((-1,1),(1,1),(-1,-1),(1,-1))):
  if (f+df,r+dr) in C2:A[n][di]=C2[(f+df,r+dr)]
  if (f+df*2,r+dr*2) in C2:J[n][di]=C2[(f+df*2,r+dr*2)]
R=[int(N[i][1])-1 for i in range(32)]
def P(board,move,side):
 b=list(board);piece=b[move[0]]
 for i in range(len(move)-1):
  fr=move[i];to=move[i+1];b[to]=piece;b[fr]='.'
  if abs(ord(N[fr][0])-ord(N[to][0]))==2:
   mf=chr((ord(N[fr][0])+ord(N[to][0]))//2);mr=str((int(N[fr][1])+int(N[to][1]))//2);b[I[mf+mr]]='.'
  r=R[to]
  if piece.islower() and ((side=='b' and r==7) or (side=='w' and r==0)):piece=piece.upper();b[to]=piece
 return b
def H(board,side,sq,visited):
 p=board[sq];king=p.isupper()
 dirs=[0,1,2,3] if king else ([0,1] if side=='b' else [2,3])
 enemy='w' if side=='b' else 'b';res=[]
 for d in dirs:
  mid=A[sq][d];land=J[sq][d]
  if mid<0 or land<0:continue
  if board[mid].lower()!=enemy:continue
  if board[land]!='.':continue
  if land in visited:continue
  nb=list(board);nb[land]=p;nb[sq]='.';nb[mid]='.'
  promoted=False
  if not king:
   r=R[land]
   if (side=='b' and r==7) or (side=='w' and r==0):nb[land]=p.upper();promoted=True
  nv=visited|{land}
  if promoted:res.append((sq,land))
  else:
   subs=H(nb,side,land,nv)
   if subs:
    for s in subs:res.append((sq,)+s)
   else:res.append((sq,land))
 return res
def G(board,side):
 caps=[]
 for sq in range(32):
  p=board[sq]
  if p=='.' or p.lower()!=side:continue
  caps += [tuple(s) for s in H(board,side,sq,{sq})]
 if caps:return caps
 moves=[]
 for sq in range(32):
  p=board[sq]
  if p=='.' or p.lower()!=side:continue
  king=p.isupper()
  dirs=[0,1,2,3] if king else ([0,1] if side=='b' else [2,3])
  for d in dirs:
   land=A[sq][d]
   if land!=-1 and board[land]=='.':moves.append((sq,land))
 return moves
def E(board):
 s=0
 for i,p in enumerate(board):
  if p=='b':s+=100+10*R[i]
  elif p=='B':s+=300
  elif p=='w':s-=100+10*(7-R[i])
  elif p=='W':s-=300
 return s
T={}
C=[0];K=[0];BUD=6000
def S(board,side,depth,alpha,beta):
 C[0]+=1
 if C[0]>BUD:
  v=E(board);return v if side=='b' else -v
 moves=G(board,side)
 if not moves:return -1000000
 if depth==0:
  v=E(board);return v if side=='b' else -v
 key=(tuple(board),side)
 if key in T:
  d,val,flag,_=T[key]
  if d>=depth:
   if flag==0:return val
   if flag==1 and val>=beta:return val
   if flag==2 and val<=alpha:return val
 best=-10**9;alpha0=alpha
 for m in moves:
  nb=P(board,m,side);ns='w' if side=='b' else 'b'
  val=-S(nb,ns,depth-1,-beta,-alpha)
  if val>best:best=val
  if val>alpha:alpha=val
  if alpha>=beta:break
 flag=0
 if best>=beta:flag=1
 elif best<=alpha0:flag=2
 T[key]=(depth,best,flag,None)
 return best
def M(board,side):
 global C
 C[0]=0
 dep=4 if K[0]<60000 else 6
 dep=3 if K[0]<25000 else dep
 moves=G(board,side)
 if len(moves)==1:return moves[0]
 best=None;bestv=-10**9;alpha=-10**9;beta=10**9
 for m in moves:
  nb=P(board,m,side);ns='w' if side=='b' else 'b'
  val=-S(nb,ns,dep,-beta,-alpha)
  if val>bestv:bestv=val;best=m
  if val>alpha:alpha=val
  if alpha>=beta:break
 return best
def main():
 n=0
 while True:
  try:d=post('/game',{})
  except Exception:time.sleep(0.05);continue
  st=d.get('status')
  if st=='done':
   n+=1
   if n>40:break
   time.sleep(0.05);continue
  n=0
  if st=='over':
   time.sleep(0.05);continue
  if st!='your_move':
   time.sleep(0.005);continue
  K[0]=d['clock_left_ms']
  parts=d['position'].split()
  board=list(parts[0]);side=parts[1]
  mv=M(board,side) or G(board,side)[0]
  try:post('/move',{'game':d['game'],'move':''.join(N[i] for i in mv)})
  except Exception:time.sleep(0.01)
main()
