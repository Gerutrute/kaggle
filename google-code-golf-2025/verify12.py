import json
from task012 import p
data=json.load(open('task012.json'))
ok=True
for section in ['train','test','arc-gen']:
    for ex in data[section]:
        if p(ex['input']) != ex['output']:
            print('Mismatch in', section)
            ok=False
if ok:
    print('All match')
