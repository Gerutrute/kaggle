def p(g):
    r=len(g); c=len(g[0])
    o=[row[:] for row in g]
    for i in range(r):
        for j in range(c):
            v=g[i][j]
            if v==1:
                for di,dj in ((-1,0),(1,0),(0,-1),(0,1)):
                    ii=i+di; jj=j+dj
                    if 0<=ii<r and 0<=jj<c and o[ii][jj]==0:
                        o[ii][jj]=7
            elif v==2:
                for di,dj in ((-1,-1),(-1,1),(1,-1),(1,1)):
                    ii=i+di; jj=j+dj
                    if 0<=ii<r and 0<=jj<c and o[ii][jj]==0:
                        o[ii][jj]=4
    return o
