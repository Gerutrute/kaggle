def p(g):
  R,C=len(g),len(g[0])
  A=[r[:] for r in g]

  # 0-도형 탐색(BFS)
  def comps():
    vis=[[0]*C for _ in range(R)]
    for i in range(R):
      for j in range(C):
        if A[i][j]==0 and not vis[i][j]:
          q=[(i,j)]; vis[i][j]=1; comp=[(i,j)]
          for x,y in q:
            for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
              nx,ny=x+dx,y+dy
              if 0<=nx<R and 0<=ny<C and A[nx][ny]==0 and not vis[nx][ny]:
                vis[nx][ny]=1; q.append((nx,ny)); comp.append((nx,ny))
          # comp: 해당 0-도형의 좌표 목록
          yield comp

  # 사각 경계 + 바깥 한 겹 확장한 창과 그 테두리 시퀀스 만들기
  def window_and_border(coords):
    r0=min(x for x,_ in coords); r1=max(x for x,_ in coords)
    c0=min(y for _,y in coords); c1=max(y for _,y in coords)
    # 바깥 한 겹
    r0=max(0,r0-1); c0=max(0,c0-1); r1=min(R-1,r1+1); c1=min(C-1,c1+1)
    H,W=r1-r0+1,c1-c0+1
    # 테두리 시퀀스(시계방향, top -> right -> bottom -> left)
    top=[A[r0][y] for y in range(c0,c1+1)]
    right=[A[x][c1] for x in range(r0+1,r1)]
    bottom=[A[r1][y] for y in range(c1,c0-1,-1)]
    left=[A[x][c0] for x in range(r1-1,r0,-1)]
    border=tuple(top+right+bottom+left)
    return (r0,c0,r1,c1,H,W,border)

  # 동일 테두리 패턴 창 찾기(행 우선 순회)
  def find_match(H,W,border):
    for si in range(R-H+1):
      for sj in range(C-W+1):
        # 테두리 추출
        top=[A[si][y] for y in range(sj,sj+W)]
        right=[A[x][sj+W-1] for x in range(si+1,si+H-1)]
        bottom=[A[si+H-1][y] for y in range(sj+W-1,sj-1,-1)]
        left=[A[x][sj] for x in range(si+H-2,si,-1)]
        if tuple(top+right+bottom+left)==border:
          yield si,sj

  # 창 내부(테두리 제외) 값을 원래 0-도형 내부로 복사
  def paste_in(comp, win_i, win_j, r0,c0,r1,c1):
    comp_set=set(comp)
    for x in range(r0+1,r1):
      for y in range(c0+1,c1):
        if (x,y) in comp_set and A[x][y]==0:
          A[x][y]=A[win_i+(x-r0)][win_j+(y-c0)]

  # 메인 루프: 모든 0이 채워질 때까지 반복
  def any_zero():
    for i in range(R):
      for j in range(C):
        if A[i][j]==0: return True
    return False

  # 한 바퀴에 채운 양이 없으면 멈춤(무한루프 방지)
  changed=True
  while any_zero() and changed:
    changed=False
    for comp in comps():
      # 이미 꽉 찼으면 스킵
      if all(A[x][y]!=0 for x,y in comp): 
        continue
      r0,c0,r1,c1,H,W,border=window_and_border(comp)
      # 내부가 최소 3x3이어야 테두리-내부가 구분됨
      if H<3 or W<3: 
        continue
      for si,sj in find_match(H,W,border):
        # 매칭 창 내부가 비어있지 않은지(실제 패턴이 있는지) 확인
        filled=False
        for x in range(si+1,si+H-1):
          for y in range(sj+1,sj+W-1):
            if A[x][y]!=0:
              filled=True; break
          if filled: break
        if not filled: 
          continue
        # 복사 수행
        before=sum(A[x][y]==0 for x,y in comp)
        paste_in(comp, si, sj, r0,c0,r1,c1)
        after=sum(A[x][y]==0 for x,y in comp)
        if after<before:
          changed=True
          break  # 이 도형은 일단 한 번 채웠으니 다음 도형으로
  return A
