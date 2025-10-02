def p(g):
    R=len(g); C=len(g[0])
    o=[row[:] for row in g]
    for c in range(C):
        for r in range(R-1,0,-1):  # 아랫행부터 위로
            if o[r][c]==0 and o[r-1][c]!=0:
                o[r][c]=o[r-1][c]
                o[r-1][c]=0
    return o
