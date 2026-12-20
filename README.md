# 🇳🇴 A Short Hike – Norsk oversettelse

**[Last ned a-short-hike-norsk-v0.1.0.zip](https://github.com/mortelil/a-short-hike-norsk/releases/download/v0.1.0/a-short-hike-norsk-v0.1.0.zip)** fra [forhåndsutgaven](https://github.com/mortelil/a-short-hike-norsk/releases/tag/v0.1.0). Du får Norsk som eget språk i spillet. GitHubs «Source code»-arkiver er for bidragsytere.

Dette er en uoffisiell fanoversettelse til bokmål for **Steam-bygg 20289045**. Dialog, skilt, menyer, utstyr og fiskedagbok er gjennomgått og korrekturlest. Av 3 913 felt er 3 712 oversatt og 201 beholdt, blant annet navn, lyder og koder. Fem tomme kilderader står urørt. Spillet er ikke prøvespilt. Særlig lange linjer, knappeikoner og norske tegn må sjekkes i spillet.

## Slik installerer du

1. Lukk spillet. Du trenger Python 3.10 eller nyere, uten tilleggspakker. Installasjon og fjerning er testet på en lokal Linux-kopi av språkmalen. SteamOS og Steam Deck i skrivebordsmodus kan bruke samme fremgangsmåte. Windows er uprøvd og krever samme fil og mappeoppsett. Andre utgaver er ikke verifisert.
2. Finn A Short Hike i Steam-biblioteket. Bruk tannhjulet → Administrer → Bla gjennom lokale filer. Finn mappa som inneholder `AShortHike_Data`. Ta gjerne en kopi av `AShortHike_Data/_LANG_Custom.yarn_lines.csv`. Verktøyet tar også en sikkerhetskopi. Det rører ikke lagringsfilene.
3. Pakk ut hele ZIP-fila i en egen mappe og åpne terminalen der. Behold mappa til avinstallasjon.
4. På Linux og SteamOS kjører du `python3 prosjekt.py installer` for standardmappa `~/.steam/steam/steamapps/common/A Short Hike`. Ellers bruker du `python3 prosjekt.py installer --spill "/sti/til/A Short Hike"`. I Windows PowerShell bruker du `py -3 prosjekt.py installer --spill "STI"`. Bytt ut stien med mappa fra steg 2.
5. Start spillet og velg **Norsk** under **languages**. Se etter «innstillinger» i hovedmenyen.

## Oppdatering og hjelp

Lukk spillet og bruk samme kommando med `avinstaller` i stedet for `installer`. Da fjernes den norske fila og verktøyets sikkerhetskopi. Originalspråkene blir stående. Installer så ny versjon om ønskelig.

Hvis du fortsatt ser engelsk, sjekk språkvalget og at `AShortHike_Data/LANG_Norsk.yarn_lines.csv` finnes i riktig bibliotek. Etter en spilloppdatering kan du installere på nytt hvis både språkfila og mappa `.norsk-patch` er borte. Ved versjonsfeil, manglende tegn eller en ufullstendig installasjon kan du [melde fra](https://github.com/mortelil/a-short-hike-norsk/issues/new/choose). Behold egne endringer og sikkerhetskopien til feilen er avklart.

## Bidrag og rettigheter

Se [bidragsveiledningen](CONTRIBUTING.md) og [språkstandarden](TRANSLATION_GUIDE.md). [Utvikleren beskriver språkformatet og oppfordrer til deling av fanoversettelser](https://steamcommunity.com/app/1055540/discussions/0/3581993633007919887?ctp=4&l=english).

Egen kode er under MIT. Egne rettigheter i norsk tekst og dokumentasjon er frigitt med CC0 så langt mulig. Spillet og originalteksten tilhører sine respektive rettighetshavere. [Lisensene](LICENSE) gir ingen ytterligere rettigheter til originalverket. Prosjektet leveres uten garanti. Ansvar fraskrives så langt loven tillater.
