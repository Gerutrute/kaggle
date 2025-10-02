def p(g):
    R,C=len(g),len(g[0]);o=[r[:]for r in g]
    for i in range(R):
        for j in range(C):
            if o[i][j]==5:o[i][j]=1
    for j in range(C):
        H=[r for r in range(3)if g[r][j]==0]
        if H:
            k=next((r for r in range(3,R)if g[r][j]==5),None)
            if k is not None:
                o[min(H)][j]=1
                for r in range(3,k+1):o[r][j]=1
    return o
