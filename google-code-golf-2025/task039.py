def p(g):
    R=len(g); C=len(g[0])
    rmin, rmax = R, -1
    cmin, cmax = C, -1
    for i,row in enumerate(g):
        for j,v in enumerate(row):
            if v!=0:
                if i<rmin: rmin=i
                if i>rmax: rmax=i
                if j<cmin: cmin=j
                if j>cmax: cmax=j
    if rmax<rmin or cmax<cmin:
        hr=R//2; hc=C//2
        r0=max(0, hr-3); c0=max(0, hc-3)
        return [row[c0:c0+3] for row in g[r0:r0+3]]
    h = rmax - rmin + 1
    w = cmax - cmin + 1
    side = h if h>w else w
    half = side//2
    if half<3:
        half=3 
    r0 = rmin + half - 3
    c0 = cmin + half - 3
    if r0<0: r0=0
    if c0<0: c0=0
    if r0+3>R: r0=R-3
    if c0+3>C: c0=C-3
    return [g[r][c0:c0+3] for r in range(r0, r0+3)]

