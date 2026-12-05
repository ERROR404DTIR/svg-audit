import argparse,pathlib,sys,xml.etree.ElementTree as ET
NS='{http://www.w3.org/2000/svg}'
def inspect(path):
    root=ET.parse(path).getroot();out=[]
    if root.tag.split('}')[-1]!='svg': out.append('root is not svg')
    if not root.get('viewBox'): out.append('missing viewBox')
    if not root.get('aria-label') and root.find(NS+'title') is None and root.find(NS+'desc') is None: out.append('missing accessible name')
    for e in root.iter():
        for k,v in e.attrib.items():
            if k.endswith('href') and v.startswith(('http://','https://')): out.append('external reference: '+v)
    return out
def main():
    p=argparse.ArgumentParser();p.add_argument('paths',nargs='+');a=p.parse_args();bad=0
    for item in a.paths:
        q=pathlib.Path(item);fs=q.rglob('*.svg') if q.is_dir() else [q]
        for f in fs:
            try: issues=inspect(f)
            except (OSError,ET.ParseError) as e: issues=[str(e)]
            for x in issues: print(f'{f}: {x}')
            bad+=bool(issues)
    print(bad,'problematic file(s)');return 1 if bad else 0
if __name__=='__main__': raise SystemExit(main())