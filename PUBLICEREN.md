# 🚀 Website online zetten (met Git)

Omdat er 3.160 hoezen zijn, werkt uploaden via de website van GitHub niet
(die staat maar 100 bestanden per keer toe). Met **Git** upload je alles in één keer.
Je hoeft dit maar één keer op te zetten; bijwerken is daarna één klik.

## Stap 1 — Git installeren (eenmalig)
Heb je Git nog niet? Download het via **https://git-scm.com/download/win**
en klik tijdens de installatie steeds op "Next" (de standaardinstellingen zijn prima).
Herstart daarna je computer.

> Weet je niet of je Git hebt? Gewoon doorgaan naar stap 3 en het script
> dubbelklikken — die zegt vanzelf of Git ontbreekt.

## Stap 2 — Lege repository maken op GitHub
1. Log in op **https://github.com** (of maak gratis een account).
2. Klik rechtsboven op **+ → New repository**.
3. Geef 'm een naam, bijvoorbeeld `muziekverzameling`.
4. Zet 'm op **Public**.
5. Vink **NIET** "Add a README" aan (laat de repo helemaal leeg).
6. Klik **Create repository**.
7. Kopieer bovenaan de URL die eindigt op `.git`
   (bijv. `https://github.com/jouwnaam/muziekverzameling.git`).

## Stap 3 — Uploaden
Dubbelklik in deze map op **`1-upload-naar-github.bat`**.
- Plak de URL uit stap 2 als het script erom vraagt en druk op Enter.
- De eerste keer opent er waarschijnlijk een GitHub-inlogvenster in je browser.
  Log in en geef toestemming; draai het script daarna eventueel nog een keer.
- Wachten tot "Klaar!" verschijnt (151 MB, dus het duurt een paar minuten).

## Stap 4 — Website aanzetten
1. Ga in je repository op github.com naar **Settings → Pages**.
2. Bij **Branch** kies je `main`, map `/ (root)`, en klik **Save**.
3. Wacht een minuutje. Bovenaan verschijnt je link:
   `https://jouwnaam.github.io/muziekverzameling/`
4. Open die op je telefoon. Klaar! 🎉

## Later bijwerken
Nieuwe albums toegevoegd? Laat Claude de databestanden opnieuw exporteren,
vervang de `data-*.json` en `covers/` in deze map, en dubbelklik op
**`2-bijwerken.bat`**. Alles staat dan binnen een minuut online.
