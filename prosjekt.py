from pathlib import Path
import argparse, csv, hashlib, io, json, re, shutil, tempfile

ROOT = Path(__file__).resolve().parent
DATA = Path('AShortHike_Data')
DEFAULT = Path.home()/'.steam/steam/steamapps/common/A Short Hike'
NAME = '_LANG_Custom.yarn_lines.csv'
TARGET = 'LANG_Norsk.yarn_lines.csv'
TOKENS = re.compile(r'<[^<>\n]+>|\{\{.*?\}\}|\{[^{}]*\}|\\[nrt]|\[\w+[^\]\n]*\]|%[sdif]|\$\w+')

def check(ok, msg):
    if not ok: raise SystemExit(msg)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def write(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as f:
        f.write(data)
    Path(f.name).replace(path)

def process(raw, changes=None):
    groups={}
    reader=csv.DictReader(io.StringIO(raw.decode('utf-8-sig'),newline=''))
    records=list(reader)
    for row in records:
        key=row['LineCode']
        s=row['LineText']
        if not s.strip(): continue
        group='dialog' if key.startswith('line:') else 'annet'
        rows=groups.setdefault(group,{})
        check(key not in rows,'Duplikat '+key)
        rows[key]={'en':s,'nb':'','speaker':row['Speaker'],'node':row['StoryNode'],'comment':row['Comment']}
        if changes: row['LineText']=changes.get(group+':'+key,s)
    if changes:
        buf=io.StringIO(newline='')
        writer=csv.DictWriter(buf,fieldnames=reader.fieldnames)
        writer.writeheader()
        writer.writerows(records)
        check(list(csv.DictReader(io.StringIO(buf.getvalue(),newline='')))==records,'CSV-feil')
        return buf.getvalue().encode()
    return groups if changes is None else raw

def validate(groups,changes):
    src={g+':'+k:r['en'] for g,rows in groups.items() for k,r in rows.items()}
    for k,s in changes.items():
        check(k in src and isinstance(s,str) and s.strip() and '\0' not in s and TOKENS.findall(src[k])==TOKENS.findall(s) and re.findall(r'\r\n|\r|\n',src[k])==re.findall(r'\r\n|\r|\n',s),'Ugyldig tekst eller endrede markører '+k)

def install(folder,meta,changes,undo=False):
    base=folder/DATA
    check(meta['file']==NAME,'Ugyldig malnavn')
    src=base/NAME
    dest=base/TARGET
    state=base/'.norsk-patch'
    backup=state/'original.csv'
    digest=state/'hash'
    check(not state.is_symlink() and not dest.is_symlink(),'Uventet symbolsk lenke')
    if undo:
        check(state.is_dir() and set(state.iterdir())=={digest,backup}
              and all(f.is_file() and not f.is_symlink() for f in (digest,backup,dest)),
              'Mangler installasjon eller ukjente filer i sikkerhetsmappa')
        check(sha(dest.read_bytes())==digest.read_text(),'Den norske språkfila er endret')
        check(sha(backup.read_bytes())==meta['sha256'],'Feil sikkerhetskopi')
        dest.unlink()
        digest.unlink()
        backup.unlink()
        state.rmdir()
        return
    check(changes,'Ingen oversettelser å installere')
    check(not state.exists() and not dest.exists(),'Avinstaller tidligere patch først. Eksisterende filer beholdes.')
    check(src.is_file(),'Fant ikke språkmalen i '+str(base))
    raw=src.read_bytes()
    check(sha(raw)==meta['sha256'],'Spillversjonen stemmer ikke')
    groups=process(raw)
    changes=expand(groups, changes)
    validate(groups,changes)
    result=process(raw,changes)
    state.mkdir()
    try:
        write(backup,raw)
        write(digest,sha(result).encode())
        with tempfile.NamedTemporaryFile(dir=state) as temp:
            temp.write(result)
            temp.flush()
            dest.hardlink_to(temp.name)
    except OSError:
        shutil.rmtree(state)
        raise

def expand(groups, changes):
    result=changes.copy()
    for key,value in changes.items():
        if key.startswith(('annet:credits','annet:open')):
            lines=groups['annet'][key[6:]]['en'].split('\r\n')
            def credit(match):
                line=lines[int(match[1])]
                return line.split(' - ',1)[1] if match[2] else line
            result[key]=re.sub(r'\[\[(\d+)(\+?)\]\]',credit,value)
    return result

def unique(pairs):
    obj=dict(pairs)
    check(len(obj)==len(pairs),'Duplisert JSON-nøkkel')
    return obj

def load_patch():
    return json.loads((ROOT/'patch.json').read_text(encoding='utf8'),object_pairs_hook=unique)

def patch_main():
    ap=argparse.ArgumentParser()
    ap.add_argument('action',choices=['installer','avinstaller'])
    ap.add_argument('--spill',type=Path,default=DEFAULT)
    args=ap.parse_args()
    patch=load_patch()
    install(args.spill,patch['meta'],patch['changes'],args.action=='avinstaller')
    print('Ferdig',args.action)

if __name__=='__main__': patch_main()
