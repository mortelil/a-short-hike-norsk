"""Bygg en ferdig språkfil og ZIP fra en lokal, kontrollert språkmal."""
from pathlib import Path
import argparse
import csv
import io
import re
import shutil
import tempfile
import zipfile
from prosjekt import ROOT, DATA, NAME, TARGET, check, sha, load_patch, process, expand, validate

VERSION = '0.2.0'


def build(template, out):
    raw = template.read_bytes()
    patch = load_patch()
    check(patch['meta']['file'] == NAME, 'Ugyldig malnavn')
    check(sha(raw) == patch['meta']['sha256'], 'Feil språkmal')
    groups = process(raw)
    source = {g+':'+k: r['en'] for g, d in groups.items() for k, r in d.items()}
    keys = list(patch['changes']) + patch['unchanged']
    check(len(keys) == len(set(keys)) == 3913 and set(keys) == set(source),
          'Manglende eller doble ID-er')
    changes = expand(groups, patch['changes'])
    validate(groups, changes)
    check(all(s != source[k] for k, s in changes.items()), 'Uendret tekst blant endringer')
    check(set('æøåÆØÅ') <= set(''.join(changes.values())), 'Sjekk norske tegn')
    wide = []
    for k, v in changes.items():
        lines = re.sub(r'<[^>]*>|\{[^}]+\}\}?', '', v).replace('\\n', '\n').splitlines()
        if any(len(line) > 55 for line in lines):
            wide.append(k)
    result = process(raw, changes)
    # Kontroller hver celle, også metadata og uoversatte rader, uavhengig av skriveren.
    before = list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'), newline='')))
    after = list(csv.DictReader(io.StringIO(result.decode('utf-8'), newline='')))
    check(len(before) == len(after), 'Endret antall CSV-rader')
    for original, translated in zip(before, after):
        expected = original.copy()
        key = ('dialog:' if original['LineCode'].startswith('line:') else 'annet:') + original['LineCode']
        expected['LineText'] = changes.get(key, original['LineText'])
        check(translated == expected, 'Feil CSV-rad: ' + key)
    out.mkdir(parents=True, exist_ok=True)
    language = out / TARGET
    language.write_bytes(result)
    archive = out / f'a-short-hike-norsk-v{VERSION}.zip'
    files = {TARGET: result, **{name: (ROOT/name).read_bytes() for name in ('LESMEG.txt', 'LICENSE')}}
    with zipfile.ZipFile(archive, 'w') as z:
        for name, content in files.items():
            z.writestr(zipfile.ZipInfo(name), content, compress_type=zipfile.ZIP_DEFLATED)
    with tempfile.TemporaryDirectory(dir=out) as tmp:
        base = Path(tmp)
        with zipfile.ZipFile(archive) as z:
            check(z.namelist() == list(files) and z.testzip() is None, 'Arkivfeil')
            z.extractall(base / 'pakke')
        data = base / 'spill' / DATA
        data.mkdir(parents=True)
        (data / NAME).write_bytes(raw)
        (data / 'LANG_Annet.yarn_lines.csv').write_bytes(b'eksisterende annet sprak')
        originals = {p.name: p.read_bytes() for p in data.iterdir()}
        # Samme filkopiering som spilleren gjør, uten Python i spillerpakken.
        shutil.copyfile(base / 'pakke' / TARGET, data / TARGET)
        check((data / TARGET).read_bytes() == result, 'Feil ved kopiering')
        # Oppdatering erstatter bare norskfila; fjerning lar originalene stå.
        shutil.copyfile(base / 'pakke' / TARGET, data / TARGET)
        (data / TARGET).unlink()
        check({p.name: p.read_bytes() for p in data.iterdir()} == originals,
              'Andre språkfiler ble endret')
    (out / 'SHA256SUMS.txt').write_text(
        ''.join(f'{sha(p.read_bytes())}  {p.name}\n' for p in (language, archive)), encoding='utf-8')
    print(f'Godkjent: {len(changes)} endringer, {len(patch["unchanged"])} uendrede tekster, {len(after)} CSV-rader.')
    print('SHA-256 for språkfila:', sha(result))
    print(f'{len(wide)} tekster har linjer over 55 tegn; visuell spilltest er fortsatt nødvendig.')
    print('Bygd og kontrollert:', archive)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mal', type=Path)
    parser.add_argument('--ut', type=Path, default=ROOT/'dist')
    args = parser.parse_args()
    build(args.mal, args.ut)
