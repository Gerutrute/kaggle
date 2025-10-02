def p(g):
 r,c=len(g),len(g[0]);o=[r[:]for r in g];v=[[i<1and b for b in map(bool,r)]for i,r in enumerate(g)]
 s=[(((0,0),(0,1),(1,0),(1,1)),8),(((0,0),(0,1),(0,2)),2),(((0,0),(1,0),(2,0)),2)]
 for i in range(1,r):
  for j in range(c):
   for P,k in s:
    if all(0<=i+x<r and 0<=j+y<c and g[i+x][j+y] and not v[i+x][j+y]for x,y in P):
     for x,y in P:o[i+x][j+y]=k;v[i+x][j+y]=1
 return o
