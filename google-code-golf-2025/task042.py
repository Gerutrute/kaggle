def p(g):
    # 규칙 보완:
    # 1) 값 3의 연결 구성요소를 찾는다.
    #    - 대각 성분(±1,±1)으로 이루어진 '사선 페어'는 주변에 8을 두 곳 찍는다:
    #      (r - dr, c + 2*dc), (r + 2*dr, c - dc)
    #    - 2x2 정사각형으로만 이루어진 구성요소는 별도 처리:
    #      · 전체 3의 무게중심과의 방향으로 가능한 멀리(경계 또는 비0 전까지) 같은 크기의 블록을 이동시켜 8로 표시
    # 2) 범위 밖/비0 칸은 무시. 원래 3은 유지.
    R=len(g); C=len(g[0])
    out=[row[:] for row in g]

    # 3의 좌표 수집 및 전역 무게중심(정수 비교용 부호만 사용)
    th=[]
    for i,row in enumerate(g):
        for j,v in enumerate(row):
            if v==3:
                th.append((i,j))
    if not th:
        return out
    ar=sum(r for r,_ in th)/len(th)
    ac=sum(c for _,c in th)/len(th)
    def sgn(x):
        return (x>0) - (x<0)

    # 방문 표시로 3의 컴포넌트 분해 (4-연결 기준)
    vis=[[False]*C for _ in range(R)]
    comps=[]
    for r,c in th:
        if vis[r][c]:
            continue
        comp=[]
        q=[(r,c)]; vis[r][c]=True
        while q:
            x,y=q.pop()
            comp.append((x,y))
            for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                xx=x+dx; yy=y+dy
                if 0<=xx<R and 0<=yy<C and not vis[xx][yy] and g[xx][yy]==3:
                    vis[xx][yy]=True; q.append((xx,yy))
        comps.append(comp)

    # 1) 사선 페어 처리 (2x2 정사각형은 제외)
    three=set(th)
    for r,c in three:
        for dr,dc in ((1,1),(1,-1),(-1,1),(-1,-1)):
            r2=r+dr; c2=c+dc
            if (r2,c2) in three:
                # 2x2 정사각형의 변인지 검사: 나머지 꼭짓점들도 3이면 skip (2x2 처리로 위임)
                if (r, c2) in three and (r2, c) in three:
                    continue
                for rr,cc in ((r-dr, c+2*dc), (r+2*dr, c-dc)):
                    if 0<=rr<R and 0<=cc<C and g[rr][cc]==0:
                        out[rr][cc]=8

    # 2) 코너 여백 채우기: 바운딩 박스 밖 여백 코너에, 인접한 컴포넌트 크기만큼 8 채우기
    if th:
        # 전체 3의 바운딩 박스
        all_rs=[r for r,_ in th]; all_cs=[c for _,c in th]
        rmin=min(all_rs); rmax=max(all_rs); cmin=min(all_cs); cmax=max(all_cs)
        top=rmin; bottom=R-1-rmax; left=cmin; right=C-1-cmax
        # 컴포넌트별 바운딩 박스
        comp_boxes=[]  # (r0,r1,c0,c1)
        for comp in comps:
            rs=[r for r,_ in comp]; cs=[c for _,c in comp]
            comp_boxes.append((min(rs),max(rs),min(cs),max(cs)))

        def fill_corner(pos):
            # pos: 'tl','tr','bl','br'
            if pos=='tl':
                if top<=0 or left<=0: return
                # 가까운 컴포넌트: r0 최소, c0 최소 우선
                cand=sorted(comp_boxes, key=lambda b:(b[0],b[2]))[0]
                h=min(top, cand[1]-cand[0]+1); w=min(left, cand[3]-cand[2]+1)
                for i in range(h):
                    for j in range(w):
                        if out[i][j]==0: out[i][j]=8
            elif pos=='tr':
                if top<=0 or right<=0: return
                cand=sorted(comp_boxes, key=lambda b:(b[0],-b[3]))[0]
                h=min(top, cand[1]-cand[0]+1); w=min(right, cand[3]-cand[2]+1)
                for i in range(h):
                    for j in range(C-w, C):
                        if out[i][j]==0: out[i][j]=8
            elif pos=='bl':
                if bottom<=0 or left<=0: return
                cand=sorted(comp_boxes, key=lambda b:(-b[1], b[2]))[0]
                h=min(bottom, cand[1]-cand[0]+1); w=min(left, cand[3]-cand[2]+1)
                for i in range(R-h, R):
                    for j in range(w):
                        if out[i][j]==0: out[i][j]=8
            else:  # 'br'
                if bottom<=0 or right<=0: return
                cand=sorted(comp_boxes, key=lambda b:(-b[1], -b[3]))[0]
                h=min(bottom, cand[1]-cand[0]+1); w=min(right, cand[3]-cand[2]+1)
                for i in range(R-h, R):
                    for j in range(C-w, C):
                        if out[i][j]==0: out[i][j]=8

        fill_corner('tl'); fill_corner('tr'); fill_corner('bl'); fill_corner('br')

    return out
