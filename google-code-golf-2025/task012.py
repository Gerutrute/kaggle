def p(grid):
    H = len(grid)
    W = len(grid[0])

    centers = []  # (r, c, C, S)

    # Find plus centers where up/down/left/right share the same nonzero S around center C
    for r in range(1, H - 1):
        for c in range(1, W - 1):
            C = grid[r][c]
            if C == 0:
                continue
            up = grid[r - 1][c]
            dn = grid[r + 1][c]
            lt = grid[r][c - 1]
            rt = grid[r][c + 1]
            if up != 0 and up == dn == lt == rt:
                centers.append((r, c, C, up))

    # If no centers found, return the grid unchanged
    if not centers:
        return grid

    out = [[0 for _ in range(W)] for _ in range(H)]

    def inside(rr, cc):
        return 0 <= rr < H and 0 <= cc < W

    for r, c, C, S in centers:
        # Draw C in an X shape up to distance 2 from center
        for d in (-2, -1, 0, 1, 2):
            rr1, cc1 = r + d, c + d
            rr2, cc2 = r + d, c - d
            if inside(rr1, cc1):
                out[rr1][cc1] = C
            if inside(rr2, cc2):
                out[rr2][cc2] = C

        # Draw S in + directions at distances 1 and 2 (extend one beyond original arms)
        for k in (1, 2):
            for dr, dc in ((-k, 0), (k, 0), (0, -k), (0, k)):
                rr, cc = r + dr, c + dc
                if inside(rr, cc):
                    # Prefer C over S on overlap; only set S if empty
                    if out[rr][cc] == 0:
                        out[rr][cc] = S

    return out