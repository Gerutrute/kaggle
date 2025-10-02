def p(g):
    R=len(g); C=len(g[0])
    mid=0
    for j in range(C):
        ok=True
        for i in range(R):
            if g[i][j]!=1:
                ok=False; break
        if ok:
            mid=j; break
    w=min(mid, C-mid-1)
    L0=mid-w
    R0=mid+1
    out=[[0]*w for _ in range(R)]
    for i in range(R):
        for k in range(w):
            if g[i][L0+k]==0 and g[i][R0+k]==0:
                out[i][k]=8
    return out
