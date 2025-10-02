def p(g):
 H,W=len(g),len(g[0]);n=H//3
 for i,r in enumerate(g):
  for j,v in enumerate(r):
   if v and all((i+dx<0 or i+dx>=H or j+dy<0 or j+dy>=W or g[i+dx][j+dy]!=v)for dx,dy in((1,0),(-1,0),(0,1),(0,-1))):g[i][j]=0
 o=[]
 for I in range(3):
  a=[]
  for J in range(3):
   d={}
   for x in range(I*n,(I+1)*n):
    for y in range(J*n,(J+1)*n):
     v=g[x][y]
     if v:d[v]=d.get(v,0)+1
   a+=[max(d,key=d.get)if d else 0]
  o+=[a]
 return o
