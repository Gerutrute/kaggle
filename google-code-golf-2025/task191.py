def p(g):
    R, C = len(g), len(g[0])

    # --- 1) 파란(1) 연결요소 하나 찾기(내장만 사용: 리스트 큐)
    vis = [[0]*C for _ in range(R)]
    comp = []
    found = False
    for i in range(R):
        if found: break
        for j in range(C):
            if g[i][j] == 1 and not vis[i][j]:
                q = [(i, j)]
                vis[i][j] = 1
                qi = 0
                while qi < len(q):
                    x, y = q[qi]; qi += 1
                    comp.append((x, y))
                    for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
                        nx, ny = x+dx, y+dy
                        if 0 <= nx < R and 0 <= ny < C and g[nx][ny] == 1 and not vis[nx][ny]:
                            vis[nx][ny] = 1
                            q.append((nx, ny))
                found = True
                break
    if not comp:
        return [row[:] for row in g]

    # --- 2) 연결요소 bbox 및 마스크/패턴(상대좌표) 추출
    minr = min(i for i, j in comp); maxr = max(i for i, j in comp)
    minc = min(j for i, j in comp); maxc = max(j for i, j in comp)
    h = maxr - minr + 1
    w = maxc - minc + 1

    M0 = set((i - minr, j - minc) for (i, j) in comp)  # 파란 마스크(원본 모양 그대로)
    P0 = set((i - minr, j - minc)
             for i in range(minr, maxr+1)
             for j in range(minc, maxc+1) if g[i][j] == 4)
    if not P0:
        return [row[:] for row in g]

    # --- 3) 90° 회전 함수(좌표/크기 동시 회전)
    def rot(P, hh, ww):
        # (r,c) -> (c, hh-1-r); 새 크기: (ww, hh)
        return set((c, hh-1-r) for (r, c) in P), ww, hh

    # 4방향 회전 준비(마스크/패턴/크기)
    Ms = [M0]; Ps = [P0]; dims = [(h, w)]
    k = 0
    while k < 3:
        m, h, w = rot(Ms[-1], dims[-1][0], dims[-1][1])
        p2, _, _ = rot(Ps[-1], dims[-1][0], dims[-1][1])
        Ms.append(m); Ps.append(p2); dims.append((h, w))
        k += 1

    out = [row[:] for row in g]
    orig = (minr, minc)  # 원래(0도) 위치

    # --- 4) 전역 탐색: 윈도우 내부의 4 좌표 집합이 회전된 패턴과 "정확히 동일"할 때만 매치
    cand = []
    kk = 0
    while kk < 4:
        H, W = dims[kk]
        P = Ps[kk]
        r = -H + 1
        while r < R:
            c = -W + 1
            while c < C:
                if not (kk == 0 and (r, c) == orig):
                    # 창 내부의 4 상대좌표 수집(클리핑)
                    ins = set()
                    i0, i1 = (r if r > 0 else 0), (r+H if r+H < R else R)
                    j0, j1 = (c if c > 0 else 0), (c+W if c+W < C else C)
                    i = i0
                    while i < i1:
                        j = j0
                        while j < j1:
                            if g[i][j] == 4:
                                ins.add((i - r, j - c))
                            j += 1
                        i += 1
                    if ins == P:
                        cand.append((r, c, kk))
                c += 1
            r += 1
        kk += 1

    # 결정성: top-left 사전순 처리
    cand.sort()

    # --- 5) 칠하기: 사각형 전체 채우지 않고, "마스크 M" 좌표만 1로, 패턴 P 좌표는 4로 복원
    for (r, c, kk) in cand:
        H, W = dims[kk]; M = Ms[kk]; P = Ps[kk]
        for (mr, mc) in M:
            rr, cc = r + mr, c + mc
            if 0 <= rr < R and 0 <= cc < C:
                out[rr][cc] = 1
        for (pr, pc) in P:
            rr, cc = r + pr, c + pc
            if 0 <= rr < R and 0 <= cc < C:
                out[rr][cc] = 4

    return out
