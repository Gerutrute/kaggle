def p(g):
 R,C=len(g),len(g[0]);h=[r[:]for r in g];Z=range;N=lambda v:v and v-5
 for j in Z(C):
  s=[i for i in Z(R)if h[i][j]==5]
  if s:
   a,b=min(s),max(s);u=[i for i in Z(a)if N(h[i][j])];d=[i for i in Z(b+1,R)if N(h[i][j])]
   for i in u+d:h[i][j]=0
   for k in Z(1,len(u)+1):h[a-k][j]=5
   for k in Z(1,len(d)+1):h[b+k][j]=5
 for i in Z(R):
  s=[j for j in Z(C)if h[i][j]==5]
  if s:
   a,b=min(s),max(s);l=[j for j in Z(a)if N(h[i][j])];r=[j for j in Z(b+1,C)if N(h[i][j])]
   for j in l+r:h[i][j]=0
   for k in Z(1,len(l)+1):h[i][a-k]=5
   for k in Z(1,len(r)+1):h[i][b+k]=5
 return h
