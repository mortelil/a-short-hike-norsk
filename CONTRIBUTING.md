# Bidra

Meld gjerne fra via [Ny sak](https://github.com/mortelil/a-short-hike-norsk/issues/new/choose). Du trenger ikke Git. Velg en mal og beskriv stedet, norsk tekst og hva som bør endres. Hold spillfiler og private opplysninger utenfor.

Søk etter en kort norsk frase i patch.json. Kopier ID-en til saken eller åpne fila i GitHub, trykk på blyanten og endre teksten under changes. Velg «Commit changes», opprett en gren eller fork når du blir bedt om det, og åpne en pull request. Forklar sammenhengen. Se TRANSLATION_GUIDE.md.

## Bygg fra en ren kopi

Hent kildekoden og åpne terminalen i rotmappa. Bruk Python 3.10 eller nyere med [standardbiblioteket](https://docs.python.org/3/license.html). Python følger ikke med. Kjør følgende med stien til språkmalen fra ditt eget spill.

```sh
python3 bygg.py "/sti/til/A Short Hike/AShortHike_Data/_LANG_Custom.yarn_lines.csv"
```

Verktøyet kontrollerer kildehash, ID-er, UTF-8, markører, linjeskift og norske tegn. Lange linjer gir varsel til manuell gjennomgang. Bygget avviser feil språkmal og kontrollerer hver CSV-rad mot forventet tekst og uendret metadata. Det prøver kopiering, oppdatering og fjerning i en midlertidig spillmappe, og kontrollerer at originalmalen og andre språkfiler forblir urørt. Se dist/ for LANG_Norsk.yarn_lines.csv, ZIP med språkfil og veiledning, og SHA256SUMS.txt. Spilleren trenger ikke Python. prosjekt.py beholdes som byggebibliotek og for den gamle v0.1.0-installatøren, men følger ikke med spillerpakken. Prøv deretter i spillet etter README og sjekk teksten i sammenheng.

Hold originalmalen utenfor repoet. Bare godkjente filtyper og prosjektnavn slipper gjennom .gitignore. Kontroller alltid differansen. Send bare bidrag som prosjektet kan bruke, redigere og publisere. Ikke legg ved originaldialog.
