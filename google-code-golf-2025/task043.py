def p(g):
    R=len(g); C=len(g[0])
    out=[row[:] for row in g]
    top_cols=[j for j in range(C) if g[0][j]==5]
    right_rows=[i for i in range(R) if g[i][C-1]==5]
    for i in right_rows:
        for j in top_cols:
            if out[i][j]==0:
                out[i][j]=2
    return out
