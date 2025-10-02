def p(g):
 R=len(g);C=len(g[0]);o=[r[:]for r in g];v=set()
 for i in range(R):
  for j in range(C):
   if g[i][j]==1 and (i,j)not in v:
    q=[(i,j)];t=[];v.add((i,j))
    while q:
     y,x=q.pop();t+=y,x
     for a,b in(1,0),(-1,0),(0,1),(0,-1):
      u,w=y+a,x+b
      if 0<=u<R and 0<=w<C and g[u][w]==1 and (u,w)not in v:
       v.add((u,w));q+=[(u,w)]
    cy=(min(t[::2])+max(t[::2]))//2;cx=(min(t[1::2])+max(t[1::2]))//2
    for x in range(C):
     if g[cy][x]-1:o[cy][x]=6
    for y in range(R):
     if g[y][cx]-1:o[y][cx]=6
 return o
