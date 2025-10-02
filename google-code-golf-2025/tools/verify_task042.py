import json, importlib.util, sys, os

def load_module(path):
    spec = importlib.util.spec_from_file_location('task042', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def main():
    base = os.path.dirname(os.path.dirname(__file__))
    py = os.path.join(base, 'task042.py')
    js = os.path.join(base, 'task042.json')
    mod = load_module(py)
    with open(js,'r') as f:
        data=json.load(f)
    ok=True
    def grid_eq(a,b):
        return a==b
    for i,ex in enumerate(data['train']):
        pred = mod.p(ex['input'])
        if not grid_eq(pred, ex['output']):
            print('train mismatch at', i)
            ok=False
    for i,ex in enumerate(data.get('test', [])):
        pred = mod.p(ex['input'])
        if not grid_eq(pred, ex['output']):
            print('test mismatch at', i)
            ok=False
    print('OK' if ok else 'FAIL')

if __name__=='__main__':
    main()

