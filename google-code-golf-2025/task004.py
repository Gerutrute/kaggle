def p(a):
 n=len(a);w=len(a[0]);g=[r[:]for r in a]
 S=[(i,j)for i in range(n)for j in range(w)if(i in(0,n-1)or j in(0,w-1))and g[i][j]==0];E=set(S)
 while S:
  i,j=S.pop()
  for d,e in((1,0),(-1,0),(0,1),(0,-1)):
   u,v=i+d,j+e
   if 0<=u<n and 0<=v<w and g[u][v]==0 and(u,v)not in E:E.add((u,v));S.append((u,v))
 h=lambda r,c:(r,c)not in E and g[r][c]==0
 for k in{x for r in g for x in r if x}:
  b=n
  for i in range(n-1,-1,-1):
   if k in g[i]and any(h(i,c)for c in range(w)):b=i;break
  if b<n:
   for i in range(b):
    R=g[i]
    for j in range(w-2,-1,-1):
     if R[j]==k and R[j+1]==0:R[j]=0;R[j+1]=k
   R=g[b]
   for j in range(w):
    if j and R[j-1]==k and h(b,j):R[j]=k;R[j-1]=0;break
 return g