def p(g):
    r,c=len(g),len(g[0])
    zr=[i for i,row in enumerate(g) if all(v==0 for v in row)]
    zc=[j for j in range(c) if all(g[i][j]==0 for i in range(r))]
    if not zr or not zc:  # 완전 빈 행/열이 없으면 원본 반환
        return g

    # 4개 사분면 경계
    bounds=[
        (0, zr[0]-1, 0, zc[0]-1),          # TL
        (0, zr[0]-1, zc[-1]+1, c-1),       # TR
        (zr[-1]+1, r-1, 0, zc[0]-1),       # BL
        (zr[-1]+1, r-1, zc[-1]+1, c-1)     # BR
    ]

    # 각 사분면의 최빈 비제로 값 계산
    cols=[]
    for r0,r1,c0,c1 in bounds:
        d={}
        for i in range(r0, r1+1):
            row=g[i]
            for j in range(c0, c1+1):
                v=row[j]
                if v: d[v]=d.get(v,0)+1
        if d:
            mv=0; mk=0
            for k,v in d.items():
                if v>mv: mv=v; mk=k
            cols.append(mk)
        else:
            cols.append(0)

    # 값별 등장 사분면 수 집계 후, 유일하게 나타난 비제로 값을 가진 사분면 선택
    cnt={}
    for x in cols: cnt[x]=cnt.get(x,0)+1
    for i,x in enumerate(cols):
        if x and cnt[x]==1:
            r0,r1,c0,c1=bounds[i]
            return [row[c0:c1+1] for row in g[r0:r1+1]]

    # 그런 값이 없으면 TL 반환
    r0,r1,c0,c1=bounds[0]
    return [row[c0:c1+1] for row in g[r0:r1+1]]
