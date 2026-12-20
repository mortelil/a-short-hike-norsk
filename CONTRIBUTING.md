# Bidra

Meld gjerne fra via [Ny sak](https://github.com/mortelil/a-short-hike-norsk/issues/new/choose). Du trenger ikke Git. Velg en mal og beskriv stedet, norsk tekst og hva som bør endres. Hold spillfiler og private opplysninger utenfor.

Søk etter en kort norsk frase i patch.json. Kopier ID-en til saken eller åpne fila i GitHub, trykk på blyanten og endre teksten under changes. Velg «Commit changes», opprett en gren eller fork når du blir bedt om det, og åpne en pull request. Forklar sammenhengen. Se TRANSLATION_GUIDE.md.

## Bygg fra en ren kopi

Hent kildekoden og åpne terminalen i rotmappa. Bruk Python 3.10 eller nyere med [standardbiblioteket](https://docs.python.org/3/license.html). Python følger ikke med. Kjør følgende med stien til språkmalen fra ditt eget spill.

```sh
python3 bygg.py "/sti/til/A Short Hike/AShortHike_Data/_LANG_Custom.yarn_lines.csv"
```

Verktøyet kontrollerer kildehash, ID-er, UTF-8, markører, linjeskift og norske tegn. Lange linjer gir varsel til manuell gjennomgang. Det prøver installasjon og avinstallasjon i en midlertidig mappe, også med feil versjon og endret fil. Se dist/ for ZIP og SHA256SUMS.txt. Prøv deretter i spillet etter README og sjekk teksten i sammenheng.

Hold originalmalen utenfor repoet. Bare godkjente filtyper og prosjektnavn slipper gjennom .gitignore. Kontroller alltid differansen. Ved innsending må du ha rett til å dele bidraget og godta MIT for egen kode og CC0 for egne tekstbidrag som beskrevet i LICENSE. Ikke legg ved originaldialog.
