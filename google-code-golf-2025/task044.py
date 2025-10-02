def p(g):
    # 새로운 규칙 정리(데이터 재탐색 기반):
    # - 회색(5) 4-연결 성분의 바운딩 박스 내부에서 테두리를 접하지 않는 0-영역(구멍)을 찾는다.
    # - 구멍은 사례상 "직사각형"이며, 구멍의 크기(h×w)에 맞는 외부(5가 아닌) "단색 직사각형 블록"을 찾는다.
    # - 가장 가까운(구멍 중심과 블록 중심의 맨해튼 거리 최소) 블록을 선택해 구멍에 채워 넣고,
    #   해당 블록의 원래 위치는 0으로 지운다. 여러 구멍/블록이 있을 수 있어 매칭은 1:1로 처리한다.
    R=len(g); C=len(g[0])
    out=[row[:] for row in g]

    # 4-연결 성분 탐색 유틸(불리언 마스크용)
    def comp_mask(mask, target=True):
        vis=[[False]*C for _ in range(R)]
        comps=[]
        for i in range(R):
            for j in range(C):
                if not vis[i][j] and mask[i][j]==target:
                    q=[(i,j)]; vis[i][j]=True; cells=[]
                    while q:
                        x,y=q.pop()
                        cells.append((x,y))
                        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                            xx=x+dx; yy=y+dy
                            if 0<=xx<R and 0<=yy<C and not vis[xx][yy] and mask[xx][yy]==target:
                                vis[xx][yy]=True; q.append((xx,yy))
                    comps.append(cells)
        return comps

    # 회색(5) 성분
    is5=[[g[i][j]==5 for j in range(C)] for i in range(R)]
    five_comps=comp_mask(is5, True)

    # 외부 단색 직사각형 블록 사전 수집: 색 c!=0,5 인 4-연결 성분 중 바운딩박스가 꽉 찬 직사각형만 채택
    vis=[[False]*C for _ in range(R)]
    blocks=[]  # (r0,c0,h,w,color, center_r, center_c)
    for i in range(R):
        for j in range(C):
            v=g[i][j]
            if v==0 or v==5 or vis[i][j]:
                continue
            # 4-연결 성분 수집
            q=[(i,j)]; vis[i][j]=True; cells=[(i,j)]
            while q:
                x,y=q.pop()
                for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                    xx=x+dx; yy=y+dy
                    if 0<=xx<R and 0<=yy<C and not vis[xx][yy] and g[xx][yy]==v:
                        vis[xx][yy]=True; q.append((xx,yy)); cells.append((xx,yy))
            rs=[r for r,_ in cells]; cs=[c for _,c in cells]
            r0,r1=min(rs),max(rs); c0,c1=min(cs),max(cs)
            h=r1-r0+1; w=c1-c0+1
            # 바운딩박스가 모두 동일 색으로 꽉 차 있는지 확인(직사각형)
            ok=True
            for x in range(r0,r1+1):
                for y in range(c0,c1+1):
                    if g[x][y]!=v:
                        ok=False; break
                if not ok: break
            if not ok:
                continue
            # 블록 중심(실수) 계산
            cr=r0 + (h-1)/2.0; cc=c0 + (w-1)/2.0
            blocks.append([r0,c0,h,w,v,cr,cc,False])  # used=False

    # 각 5-성분에서 구멍 찾기
    for cells in five_comps:
        rs=[r for r,_ in cells]; cs=[c for _,c in cells]
        rmin,rmax=min(rs),max(rs); cmin,cmax=min(cs),max(cs)
        hbox=rmax-rmin+1; wbox=cmax-cmin+1
        # 박스 내 0 마스크
        zmask=[[False]*wbox for _ in range(hbox)]
        for i in range(rmin, rmax+1):
            for j in range(cmin, cmax+1):
                if g[i][j]==0:
                    zmask[i-rmin][j-cmin]=True
        # 구멍(0 성분) 찾기
        zcomps=comp_mask(zmask, True)
        holes=[]  # (r0,c0,h,w, center_r, center_c)
        for comp in zcomps:
            # 박스 테두리 접촉 여부 검사
            touch=False
            for ri,ci in comp:
                ai=ri+rmin; aj=ci+cmin
                if ai==rmin or ai==rmax or aj==cmin or aj==cmax:
                    touch=True; break
            if touch:
                continue
            rr=[ri for ri,_ in comp]; cc=[ci for _,ci in comp]
            hr0,hr1=min(rr),max(rr); hc0,hc1=min(cc),max(cc)
            hh=hr1-hr0+1; ww=hc1-hc0+1
            # 직사각형 구멍 여부 확인
            ok=True
            for x in range(hr0,hr1+1):
                for y in range(hc0,hc1+1):
                    if not zmask[x][y]:
                        ok=False; break
                if not ok: break
            if not ok:
                continue
            cr=rmin+hr0 + (hh-1)/2.0; cc=cmin+hc0 + (ww-1)/2.0
            holes.append([rmin+hr0, cmin+hc0, hh, ww, cr, cc])

        # 구멍과 외부 블록 매칭(가까운 블록 우선)
        for h_r0, h_c0, hh, ww, h_cr, h_cc in holes:
            best=None; bi=-1
            for idx,b in enumerate(blocks):
                r0,c0,h,w,v,cr,cc,used=b
                if used or h!=hh or w!=ww:
                    continue
                d=abs(cr-h_cr)+abs(cc-h_cc)
                if best is None or d<best[0]:
                    best=(d, idx)
            if best is None:
                continue
            idx=best[1]
            r0,c0,h,w,v,cr,cc,used=blocks[idx]
            blocks[idx][7]=True  # mark used
            # 원래 블록 자리를 0으로, 구멍에 색 채우기
            for i in range(h):
                for j in range(w):
                    out[r0+i][c0+j]=0
                    out[h_r0+i][h_c0+j]=v

    return out
