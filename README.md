# 🎵 Muziekverzameling

Een doorzoekbare mini-database van onze muziekverzameling, gemaakt uit de Catraxx-databases.
Bedoeld om snel op je telefoon te checken of we een album al hebben — bijvoorbeeld op een rommelmarkt.

**Inhoud:** 3.400 albums
- CD's: 817
- Vinyl: 2.072
- Frank Zappa: 286
- Frank Zappa Bootlegs: 225

Met 3.160 albumhoezen.

## 📱 Gebruiken

Open de gepubliceerde link (zie hieronder) in de browser op je telefoon.
Typ een deel van de **artiest**, **titel**, **label** of **catalogusnummer** in de zoekbalk.
Tik op een album om de hoes en alle details te zien.

> Tip: zet de pagina op je telefoon vast op je beginscherm (in Safari/Chrome via "Deel → Zet op beginscherm"), dan opent het als een app.

## 🚀 Online zetten met GitHub Pages (gratis)

Zie **`PUBLICEREN.md`** voor de volledige stappen.

Kort samengevat: omdat er 3.160 hoezen zijn, werkt uploaden via de website van
GitHub niet (die staat maar 100 bestanden per keer toe). Gebruik daarom **Git**:
dubbelklik op **`1-upload-naar-github.bat`** en volg de aanwijzingen. Daarna zet je
in **Settings → Pages** de website aan en krijg je je telefoon-link.

## 🔄 Later bijwerken

Als jullie nieuwe albums aan Catraxx toevoegen, exporteer je opnieuw en vervang je de databestanden.
Zie `HEREXPORTEREN.md` voor de stappen. In de praktijk:
vervang de `data-*.json` bestanden en de map `covers/` in je repository, de rest blijft hetzelfde.

## 📁 Wat zit erin

- `index.html` — de zoek-app (dit is alles wat de browser nodig heeft)
- `data-cds.json`, `data-vinyl.json`, `data-zappa.json`, `data-bootlegs.json` — de albumgegevens
- `manifest.json` — overzicht met aantallen
- `covers/` — de albumhoezen, per collectie
- `.nojekyll` — technisch bestandje zodat GitHub de hoezen goed toont
- `PUBLICEREN.md` — stap-voor-stap uitleg om online te zetten
- `1-upload-naar-github.bat` — dubbelklik om alles in één keer te uploaden
- `2-bijwerken.bat` — dubbelklik om latere wijzigingen te uploaden
