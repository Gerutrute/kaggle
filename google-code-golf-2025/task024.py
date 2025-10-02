def p(g):
    R=len(g); C=len(g[0])
    rows1=set()
    rows3=set()
    cols2=set()
    for i,row in enumerate(g):
        if 1 in row:
            rows1.add(i)
        if 3 in row:
            rows3.add(i)
    for j in range(C):
        for i in range(R):
            if g[i][j]==2:
                cols2.add(j)
                break
    out=[[0]*C for _ in range(R)]
    for j in cols2:
        for i in range(R):
            out[i][j]=2
    for i in rows3:
        out[i]=[3]*C
    for i in rows1:
        out[i]=[1]*C
    return out
