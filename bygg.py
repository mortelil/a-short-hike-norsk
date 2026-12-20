"""Bygg og prøv ZIP-pakken med en lokal språkmal."""
from pathlib import Path
import argparse, re, subprocess, sys, tempfile, zipfile
from prosjekt import ROOT, DATA, NAME, TARGET, check, sha, load_patch, process, expand, validate

files=['prosjekt.py','patch.json','LESMEG.txt','LICENSE','LICENSES/MIT.txt','LICENSES/CC0-1.0.txt']
parser=argparse.ArgumentParser()
parser.add_argument('mal',type=Path)
args=parser.parse_args()
raw=args.mal.read_bytes()
patch=load_patch()
check(sha(raw)==patch['meta']['sha256'],'Feil språkmal')
groups=process(raw)
source={g+':'+k:r['en'] for g,d in groups.items() for k,r in d.items()}
keys=list(patch['changes'])+patch['unchanged']
check(len(keys)==len(set(keys))==3913 and set(keys)==set(source),'Manglende eller doble ID-er')
changes=expand(groups,patch['changes'])
validate(groups,changes)
check(all(s!=source[k] for k,s in changes.items()),'Uendret tekst blant endringer')
check(set('æøåÆØÅ')<=set(''.join(changes.values())),'Sjekk norske tegn')
for k,v in changes.items():
    lines=re.sub(r'<[^>]*>|\{[^}]+\}\}?','',v).replace('\\n','\n').splitlines()
    if any(len(line)>55 for line in lines):
        print('Sjekk bredde i spillet',k)
out=ROOT/'dist'
out.mkdir(exist_ok=True)
archive=out/'a-short-hike-norsk-v0.1.0.zip'
with zipfile.ZipFile(archive,'w') as z:
    for name in files:
        z.writestr(zipfile.ZipInfo(name), (ROOT/name).read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
with tempfile.TemporaryDirectory(dir=out) as tmp:
    base=Path(tmp)
    with zipfile.ZipFile(archive) as z:
        check(z.namelist()==files and not z.testzip(),'Arkivfeil')
        z.extractall(base)
    game=base/'A Short Hike'
    data=game/DATA
    data.mkdir(parents=True)
    src=data/NAME
    dest=data/TARGET
    def run(action='installer',ok=True):
        result=subprocess.run([sys.executable,base/'prosjekt.py',action,'--spill',game],capture_output=True)
        check((result.returncode==0)==ok,result.stderr.decode())
    src.write_bytes(raw+b'!')
    run(ok=False)
    src.write_bytes(raw)
    run()
    result=dest.read_bytes()
    check((data/'.norsk-patch/original.csv').read_bytes()==raw,'Mangler kopi')
    check(result==process(raw,changes),'Feil ved gjenlesing')
    run(ok=False)
    dest.write_bytes(result+b'!')
    run('avinstaller',False)
    dest.write_bytes(result)
    run('avinstaller')
    check(list(data.iterdir())==[src] and src.read_bytes()==raw,'Feil ved tilbakeføring')
    print('Godkjent',len(changes),'endringer. SHA-256 for språkfila',sha(result))
(out/'SHA256SUMS.txt').write_text(sha(archive.read_bytes())+'  '+archive.name+'\n')
