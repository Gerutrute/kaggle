def p(g):
    R=len(g); C=len(g[0])
    edges=[]
    top=g[0]
    if all(v==top[0] for v in top) and top[0]!=0:
        edges.append(('top', top[0]))
    bottom=g[-1]
    if all(v==bottom[0] for v in bottom) and bottom[0]!=0:
        edges.append(('bottom', bottom[0]))
    left_col=[g[i][0] for i in range(R)]
    if all(v==left_col[0] for v in left_col) and left_col[0]!=0:
        edges.append(('left', left_col[0]))
    right_col=[g[i][-1] for i in range(R)]
    if all(v==right_col[0] for v in right_col) and right_col[0]!=0:
        edges.append(('right', right_col[0]))
    prio={'top':0,'bottom':1,'left':2,'right':3}
    out=[row[:] for row in g]
    for i in range(R):
        for j in range(C):
            if g[i][j]==3 and edges:
                best=None
                for name,color in edges:
                    if name=='top':
                        d=i
                    elif name=='bottom':
                        d=R-1-i
                    elif name=='left':
                        d=j
                    else:
                        d=C-1-j
                    key=(d, prio[name])
                    if best is None or key<best[0]:
                        best=(key, color)
                out[i][j]=best[1]
    return out
