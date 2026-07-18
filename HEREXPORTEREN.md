# 🔄 Verzameling bijwerken

Wanneer jullie nieuwe albums in Catraxx hebben gezet en de website wilt bijwerken.

## Wat je nodig hebt
- De vier Catraxx-databasebestanden (`.mdb`): `Cd's.mdb`, `Vinyl.mdb`, `Frank Zappa.mdb`, `Frank Zappa Bootlegs.mdb`
- Eventueel `AlbumCovers.zip` (voor extra hoezen bij vinyl)

## De makkelijkste manier
Vraag het gewoon opnieuw aan Claude: geef de bijgewerkte `.mdb`-bestanden en zeg
*"werk de muziekverzameling-website bij met deze nieuwe databases"*. Claude draait de export
en levert nieuwe `data-*.json` bestanden en een bijgewerkte `covers/` map.

Daarna in GitHub: upload de nieuwe `data-*.json` en `covers/` (overschrijf de oude). De rest blijft staan.

## Handmatig (voor de techneut)
Het script `herexport.py` doet het werk. Het heeft `mdbtools` en Python met `Pillow` nodig.
Pas bovenin het script de paden aan (`SRC` = map met de .mdb's, `OUT` = doelmap) en draai:

```
python3 herexport.py cds
python3 herexport.py vinyl
python3 herexport.py zappa
python3 herexport.py bootlegs
```

Elke collectie schrijft een `data-<naam>.json` en vult `covers/<naam>/` met herschaalde hoezen (max 500px).
