def p(g):
    H,W=len(g),len(g[0]);o=[[0]*W for _ in g]
    C=[(j,g[0][j] or g[-1][j]) for j in range(W) if g[0][j] or g[-1][j]]
    if C:
        C=sorted(C);J=[j for j,_ in C];c=[x for _,x in C]
        d=J[1]-J[0] if len(J)>1 else 1;k=0
        for j in range(J[0],W,d):
            v=c[k%len(c)];k+=1
            for i in range(H): o[i][j]=v
    R=[(i,g[i][0] or g[i][-1]) for i in range(H) if g[i][0] or g[i][-1]]
    if R:
        R=sorted(R);I=[i for i,_ in R];c=[x for _,x in R]
        d=I[1]-I[0] if len(I)>1 else 1;k=0
        for i in range(I[0],H,d):
            v=c[k%len(c)];k+=1
            for j in range(W): o[i][j]=v
    return o
