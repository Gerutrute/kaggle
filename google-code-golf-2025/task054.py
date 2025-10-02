def p(g):
    # 규칙 구현(요약):
    # 1) 전체 격자에서 최빈색 D를 구한다.
    # 2) 값 1로 이뤄진 영역(4-연결 성분)마다 기준점(3)을 찾는다.
    # 3) 각 기준점에서 십자(행/열) 방향으로 D를 만날 때까지 2로 확장해 그린다(교차점 자체는 3 유지).
    #    기준점의 대각선 인접 4칸은 성분 내부일 때 3으로 표시한다.
    # 4) 성분 외부에 남은 2/3은 D로 덮어 정규화한다.
    R=len(g); C=len(g[0])
    out=[row[:] for row in g]

    # 1) 최빈색 D 산정(전체 격자 기준)
    from collections import Counter
    flat=[v for row in g for v in row]
    D=Counter(flat).most_common(1)[0][0]

    # 2) 1-성분 분해 (3도 성분 내부로 간주해 포함)
    vis=[[False]*C for _ in range(R)]
    comps=[]
    for i in range(R):
        for j in range(C):
            if not vis[i][j] and g[i][j] in (1,3):
                q=[(i,j)]; vis[i][j]=True; cells=[(i,j)]
                while q:
                    x,y=q.pop()
                    for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                        xx=x+dx; yy=y+dy
                        if 0<=xx<R and 0<=yy<C and not vis[xx][yy] and g[xx][yy] in (1,3):
                            vis[xx][yy]=True; q.append((xx,yy)); cells.append((xx,yy))
                comps.append(cells)

    # 3) 각 성분 처리: 기준점 중심 십자 확장(2), 대각(3)
    for cells in comps:
        s=None
        sset=set(cells)
        for (r,c) in cells:
            if g[r][c]==3:
                s=(r,c); break
        if not s:
            continue
        sr,sc=s
        # 성분 내부는 기본 1로 복구
        for r,c in cells:
            out[r][c]=1
        # 기준점은 3 유지
        out[sr][sc]=3
        # 십자 확장: 좌/우/상/하로 D를 만날 때까지 2로 칠함 (경계/비D면 계속)
        def extend(dr,dc):
            r,c=sr+dr,sc+dc
            while 0<=r<R and 0<=c<C and out[r][c]!=D:
                out[r][c]=2
                r+=dr; c+=dc
        extend(0,-1); extend(0,1); extend(-1,0); extend(1,0)
        # 대각선 인접 3: 성분 내부(원본 기준)일 때만 표시
        for dr in (-1,1):
            for dc in (-1,1):
                rr,cc=sr+dr,sc+dc
                if 0<=rr<R and 0<=cc<C and (rr,cc) in sset:
                    out[rr][cc]=3

    # 4) 성분 외부의 2/3은 D로 정규화
    comp_mask=[[False]*C for _ in range(R)]
    for cells in comps:
        for r,c in cells:
            comp_mask[r][c]=True
    for i in range(R):
        for j in range(C):
            if not comp_mask[i][j] and out[i][j] in (2,3):
                out[i][j]=D

    return out
