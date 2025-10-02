def p(g):
    R=len(g); C=len(g[0])
    out=[[0]*C for _ in range(R)]
    for v in range(1,10):
        full_rows=[i for i in range(R) if all(x==v for x in g[i])]
        full_cols=[j for j in range(C) if all(g[i][j]==v for i in range(R))]
        for i in full_rows:
            out[i]=[v]*C
        for j in full_cols:
            for i in range(R):
                out[i][j]=v
        if not full_rows and not full_cols:
            continue
        for i in range(R):
            row=g[i]
            for j in range(C):
                if row[j]!=v:
                    continue
                for r0 in full_rows:
                    if i<r0 and r0-1>=0:
                        out[r0-1][j]=v
                    elif i>r0 and r0+1<R:
                        out[r0+1][j]=v
                for c0 in full_cols:
                    if j<c0 and c0-1>=0:
                        out[i][c0-1]=v
                    elif j>c0 and c0+1<C:
                        out[i][c0+1]=v
    return out
