import json, os

base=os.path.dirname(os.path.dirname(__file__))
with open(os.path.join(base,'task054.json'),'r') as f:
    j=json.load(f)

def diff(ex):
    A=ex['input']; B=ex['output']
    R=len(A); C=len(A[0])
    ch=[(i,k,A[i][k],B[i][k]) for i in range(R) for k in range(C) if A[i][k]!=B[i][k]]
    return R,C,ch

R,C,ch=diff(j['train'][0])
from collections import Counter
print('shape',R,C,'changes',len(ch))
print('cols', Counter(c for _,c,_,_ in ch).most_common(10))
print('rows', Counter(r for r,_,_,_ in ch).most_common(10))
print('sample', ch[:20])

print('\nPer-row diffs:')
A=j['train'][0]['input']; B=j['train'][0]['output']
for r in range(R):
    if any(A[r][c]!=B[r][c] for c in range(C)):
        print('row',r)
        print('A',A[r])
        print('B',B[r])
