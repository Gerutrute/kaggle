def p(g):
    R=len(g); C=len(g[0])
    cnt={}
    for i,row in enumerate(g):
        for j,v in enumerate(row):
            if v:
                cnt[v]=cnt.get(v,0)+1
    if not cnt:
        return g
    d=max(cnt.items(), key=lambda x:x[1])[0]
    m=min(cnt.items(), key=lambda x:x[1])[0]
    pos=None
    for i,row in enumerate(g):
        for j,v in enumerate(row):
            if v==m:
                pos=(i,j); break
        if pos: break
    if not pos:
        return g
    r,c=pos
    dirs=[(-1,0,'U'),(0,1,'R'),(1,0,'D'),(0,-1,'L')]
    prio={'U':0,'R':1,'D':2,'L':3}

    def walk(dr,dc):
        i=r+dr; j=c+dc
        run=0
        while 0<=i<R and 0<=j<C and g[i][j]==d:
            run+=1; i+=dr; j+=dc
        if run==0:
            return (-1, None)
        cells=[]
        while 0<=i<R and 0<=j<C and g[i][j]==0:
            cells.append((i,j)); i+=dr; j+=dc
        if 0<=i<R and 0<=j<C and g[i][j]!=0:
            return (-1, None)
        return (len(cells), cells)
    opposite={'U':'D','R':'L','D':'U','L':'R'}
    name_from_vec={(-1,0):'U',(0,1):'R',(1,0):'D',(0,-1):'L'}
    vec_from_name={'U':(-1,0),'R':(0,1),'D':(1,0),'L':(0,-1)}
    preferred=[]
    for dr,dc,name in dirs:
        ni=r+dr; nj=c+dc
        if 0<=ni<R and 0<=nj<C and g[ni][nj]==0:
            preferred.append(opposite[name])
    out=[row[:] for row in g]
    def apply_dir(name):
        dr,dc=vec_from_name[name]
        tail,cells=walk(dr,dc)
        if tail>0 and cells:
            for i,j in cells: out[i][j]=m
            return True
        return False
    for name in preferred:
        if apply_dir(name):
            return out
    best=(-1,'U',None)
    for dr,dc,name in dirs:
        tail,cells=walk(dr,dc)
        if tail>best[0] or (tail==best[0] and prio[name]<prio[best[1]]):
            best=(tail,name,cells)
    if best[0]>0 and best[2]:
        for i,j in best[2]: out[i][j]=m
        return out
    return g
