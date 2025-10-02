def p(g):
 R=len(g); C=len(g[0])
 rows=[i for i in range(R) for j in range(C) if g[i][j]==5]
 cols=[j for i in range(R) for j in range(C) if g[i][j]==5]
 r0,r1=min(rows),max(rows); c0,c1=min(cols),max(cols)
 r0=max(0, r0-1); r1=min(R-1, r1+1);return [row[c0:c1+1] for row in g[r0:r1+1]]