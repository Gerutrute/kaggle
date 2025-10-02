def p(g):
 R=len(g);C=len(g[0]);o=[r[:]for r in g]
 for i in range(R):
  for j in range(C):
   c=g[i][j]
   if c:
    k=2
    while i+k<=R and j+k<=C and all(g[i+a][j:j+k]==[c]*k for a in range(k)):k+=1
    k-=1
    if k>1:
     for t in range(k):
      r=i+t;L=j-1
      while L>=0 and o[r][L]==0:o[r][L]=c;L-=1
      Rr=j+k
      while Rr<C and o[r][Rr]==0:o[r][Rr]=c;Rr+=1
      x=j+t;U=i-1
      while U>=0 and o[U][x]==0:o[U][x]=c;U-=1
      D=i+k
      while D<R and o[D][x]==0:o[D][x]=c;D+=1
 return o
