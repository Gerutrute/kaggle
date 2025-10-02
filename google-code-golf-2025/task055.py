def p(g):
    R=len(g); C=len(g[0])
    rs=[i for i in range(R) if all(v==8 for v in g[i])]
    cs=[j for j in range(C) if all(g[i][j]==8 for i in range(R))]
    def rt(i): return 0 if rs and i<rs[0] else 2 if rs and i>rs[-1] else 1
    def ct(j): return 0 if cs and j<cs[0] else 2 if cs and j>cs[-1] else 1
    m={0:{1:2},1:{0:4,1:6,2:3},2:{1:1}}
    out=[r[:] for r in g]
    for i in range(R):
        for j in range(C):
            if g[i][j]==8: continue
            a,b=rt(i),ct(j)
            if b in m.get(a,()): out[i][j]=m[a][b]
    return out
