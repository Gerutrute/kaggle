def p(g):
 n=len({x for r in g for x in r if x});H=len(g)*n;W=len(g[0])*n
 o=[[g[i//n][j//n]for j in range(W)]for i in range(H)]
 S=2*n
 for i in range(H-S+1):
  for j in range(W-S+1):
   v=o[i][j]
   if v and (i==0 or o[i-1][j]!=v) and (j==0 or o[i][j-1]!=v) and all(o[i+a][j+b]==v for a in range(S) for b in range(S)):
    for I,J,di,dj in ((i,j,-1,-1),(i,j+S-1,-1,1),(i+S-1,j,1,-1),(i+S-1,j+S-1,1,1)):
     x,y=I+di,J+dj
     while 0<=x<H and 0<=y<W and o[x][y]==0:o[x][y]=2;x+=di;y+=dj
 return o
