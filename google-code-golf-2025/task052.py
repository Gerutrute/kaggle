def p(g):
    out=[]
    for row in g:
        n=len(row)
        first=row[0]
        mono = all(x==first for x in row)
        if mono and first!=0:
            out.append([5]*n)
        else:
            out.append([0]*n)
    return out
