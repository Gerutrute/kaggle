def p(g):
 R=len(g);C=len(g[0]);o=[r[:]for r in g]
 D=[(-1,-1),(-1,1),(1,-1),(1,1)];Q=[(-1,0),(1,0),(0,-1),(0,1)]
 for i in range(R):
  for j in range(C):
   v=g[i][j]
   if v and any(0<=i+a<R and 0<=j+b<C and g[i+a][j+b]==v for a,b in D):
    seen=set()
    for a,b in Q:
     x,y=i+a,j+b
     if 0<=x<R and 0<=y<C and g[x][y]:
      c=g[x][y]
      if (x,y)in seen:continue
      q=[(x,y)];S=[]
      seen.add((x,y))
      while q:
       u,w=q.pop();S+=u,w,
       for da,db in Q:
        r=u+da;s=w+db
        if 0<=r<R and 0<=s<C and g[r][s]==c and(r,s)not in seen:seen.add((r,s));q+=[(r,s)]
      T={(S[k],S[k+1])for k in range(0,len(S),2)}
      for r,s in list(T):
       t=2*j-s
       if 0<=t<C:T.add((r,t))
      for r,s in list(T):
       t=2*i-r
       if 0<=t<R:T.add((t,s))
      for r,s in T:o[r][s]=c
 return o
