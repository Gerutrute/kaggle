def p(g):
 R=len(g);C=len(g[0])
 a=[i for i in range(R)if 2 in g[i]];b=[j for j in range(C)if any(g[i][j]==2 for i in range(R))]
 y0,y1=a[0],a[-1];x0,x1=b[0],b[-1]
 o=[r[x0:x1+1]for r in g[y0:y1+1]]
 n=min(y1-y0-1,x1-x0-1);s=n//3;t=(n-3*s)//2
 z=[(i,j)for i in range(R)for j in range(C)if g[i][j]not in(0,2)]
 ys=[i for i,_ in z];xs=[j for _,j in z];ay,by=min(ys),max(ys);ax,bx=min(xs),max(xs);H=by-ay+1;W=bx-ax+1
 for Y in range(3):
  for X in range(3):
   v=next((g[i][j]for i in range(ay+Y*H//3,ay+(Y+1)*H//3)for j in range(ax+X*W//3,ax+(X+1)*W//3)if g[i][j]not in(0,2)),0)
   if v:
    yy=1+t+Y*s;xx=1+t+X*s
    for i in range(s):o[yy+i][xx:xx+s]=[v]*s
 return o
