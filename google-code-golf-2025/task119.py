def p(g):
 R,C=len(g),len(g[0]);o=[r[:]for r in g]
 S=lambda v:{(i,j)for i in range(R)for j in range(C)if g[i][j]==v}
 R2,C8=S(2),S(8)
 if not(R2 and C8):return o
 ry,rx=sum(i for i,_ in R2)/len(R2),sum(j for _,j in R2)/len(R2)
 A={p:{(p[0]+a,p[1]+b)for a in(-1,0,1)for b in(-1,0,1)if(a or b)and(p[0]+a,p[1]+b)in C8}for p in C8}
 s=min([p for p in C8 if len(A[p])<2]or[min(C8)]);P,U=[s],{s}
 while(T:=[q for q in A[P[-1]]if q not in U]):len(P)>1 and T.sort(key=lambda q:-((q[0]-P[-1][0]==P[-1][0]-P[-2][0])+(q[1]-P[-1][1]==P[-1][1]-P[-2][1])));U.add(T[0]);P+=T[0],
 h,t=P[0],P[-1];M=lambda p:abs(p[0]-ry)+abs(p[1]-rx);y,x=(t if M(t)>=M(h)else h)
 r0,r1=min(i for i,_ in R2),max(i for i,_ in R2);c0,c1=min(j for _,j in R2),max(j for _,j in R2)
 dy=(ry>y)-(ry<y)or(1 if abs(r1-y)>abs(y-r0)else-1);dx=(rx>x)-(rx<x)or(1 if abs(c1-x)>abs(x-c0)else-1);sgn=lambda b:-1 if b else 1;f=[0]
 for _ in range(R*C*3):
  ny,nx=y+dy,x+dx
  if not(0<=ny<R and 0<=nx<C):break
  not f[0]and g[ny][nx]==2 and[dx:=dx*sgn(0<=x+dx<C and g[y][x+dx]==2),dy:=dy*sgn(0<=y+dy<R and g[y+dy][x]==2),f.__setitem__(0,1),(ny:=y+dy),(nx:=x+dx)];
  if not(0<=ny<R and 0<=nx<C)or g[ny][nx]==2:break
  y,x=ny,nx;o[y][x]==0 and o[y].__setitem__(x,3)
 return o