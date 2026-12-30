"""Reassemble this snapshot in a new directory with only Python's standard library."""
import argparse
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import zipfile

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('destination',nargs='?',type=Path,default=Path('L11447-replay'))
    args=cli.parse_args()
    base=Path(__file__).resolve().parent
    manifest=json.loads((base/'manifest.json').read_text(encoding='ascii'))
    if args.destination.exists():
        cli.error('Choose a new output directory. No files were changed.')
    data=defaultdict(dict)
    for name in manifest:
        if name.endswith('.md'):
            data[name]['']=(base/name).read_bytes()
    for pack in sorted((base/'evidence').glob('*.zip')):
        with zipfile.ZipFile(pack) as z:
            for member in z.infolist():
                name,sep,part=member.filename.partition('.part')
                if name not in manifest or part in data[name]:
                    raise ValueError('Unexpected or duplicate member '+member.filename)
                data[name][part]=z.read(member)
    if set(data)!=set(manifest) or len(manifest)!=229:
        raise ValueError('Incomplete snapshot')
    ready={}
    for name,digest in manifest.items():
        target=(args.destination/name).resolve()
        if not target.is_relative_to(args.destination.resolve()):
            raise ValueError(name)
        content=b''.join(value for _,value in sorted(data[name].items()))
        if sha256(content).hexdigest()!=digest:
            raise ValueError('Content mismatch for '+name)
        ready[target]=content
    args.destination.mkdir(parents=True)
    for target,content in ready.items():
        target.parent.mkdir(parents=True,exist_ok=True)
        with target.open('xb') as f:
            f.write(content)
    print('Checked and restored',len(ready),'files to',args.destination)

if __name__=='__main__':
    main()
