def p(g):
 R,C=len(g),len(g[0]);V=set();L=[]
 for i in range(R):
  for j in range(C):
   if g[i][j]<1 and(i,j)not in V:
    q=[(i,j)];S=set();b=[R,C,-1,-1]
    while q:
     r,c=q.pop()
     if(r,c)in V or g[r][c]:continue
     V.add((r,c));S.add((r,c));b=[min(b[0],r),min(b[1],c),max(b[2],r),max(b[3],c)]
     q+=[(r+d[0],c+d[1])for d in[(-1,0),(1,0),(0,-1),(0,1)]if 0<=r+d[0]<R and 0<=c+d[1]<C]
    if len(S)==(b[2]-b[0]+1)*(b[3]-b[1]+1):L.append((*b,len(S)))
 if not L:return[r[:]for r in g]
 m=min(a for*_,a in L);M=max(a for*_,a in L);o=[r[:]for r in g]
 for*b,a in L:
  if(k:=8 if a==m else 1 if a==M else 0):
   for r in range(b[0],b[2]+1):o[r][b[1]:b[3]+1]=[k]*(b[3]-b[1]+1)
 return o