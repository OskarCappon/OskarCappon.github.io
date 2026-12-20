# Oskar Cappon — portfolio website

Statische portfoliosite van Oskar Cappon (muzikant, componist, sound designer, België). Gebouwd met `build.py` (alleen Python 3, geen packages) en gepubliceerd op GitHub Pages via `.github/workflows/pages.yml`. Zie README.md voor het dagelijkse werk.

## Doel en publiek
- De site moet overtuigen: **regisseurs en makers** die muziek of sound design bestellen, en **organisaties** die inclusieve, sociaal-artistieke projecten opzetten.
- Taal van de site: **Engels**.

## Vaste regels (niet van afwijken)
- Alleen de naam **Oskar Cappon** op de site. Nooit "vzw Par" of "PAR".
- Schrijf nooit "met en zonder beperking" / "with and without disabilities" / "musicians with disabilities". Spreek altijd over **inclusieve projecten** ("inclusive project", "inclusive music residency").
- Placeholders `[PHOTOGRAPHER]` en `[photographers]` blijven staan tot Oskar de namen geeft. Verzin geen namen.
- Foto's van deelnemers (River Studio, Les ami.e.s de la nature) pas online zetten na toestemming. Het bijschrift zegt dat nu.

## Structuur
```
build.py                       bouwt _site/ (gedeelde head/header/footer, vorige/volgende, <picture>+AVIF, sitemap)
src/index.html                 homepage-inhoud (accordeon met 4 rijen)
src/projects/<slug>.html       15 projectpagina's: kopblok (title, pillar, status, lead, - feiten) + inhoud
src/email.txt                  contactadres, ingevuld via {{email}} (niet hardcoden in de html)
src/assets/site.css            alle opmaak, met klassen; mobiel eerst, desktop vanaf 900px
src/assets/site.js             accordeon: één rij open, icoon groeit (via aria-expanded), #hash opent een rij
src/assets/img/                webversies (jpg + avif, -800 varianten) gemaakt door tools/images.sh
src/icons/*.svg                isometrische lijntekeningen van de rijkoppen
images/                        originele foto's (niet gepubliceerd)
design/*.dc.html               bronbestanden uit het Claude design canvas (alleen referentie; convert.py is weg, de html in src/ is de bron)
```
Bouwen: `python3 build.py`; bekijken: `python3 -m http.server 8000 --directory _site`.
Volgorde van projecten (en vorige/volgende) staat in `PILLARS` in build.py.

## Homepage (index.html)
Bovenaan: naam, navigatie, hero "Musician. Composer. Sound designer.", portret, en een **Listen**-balk met 3 tracks (links naar SoundCloud/Spotify, geen speler):
- Wodiwo · Joko Soko → https://soundcloud.com/wodiwo/joko-soko-mp3
- NANOCA · Miyako Bushi → nu de NANOCA-artiestenpagina; **directe tracklink ontbreekt nog**
- ZLDR · Zwart → https://open.spotify.com/track/3KGvvlV79Vh9dj8QiX2pCP

Rijen (één tegelijk open, standaard 01 open; `index.html#composition` opent rij 02):
| # | Rij | id | Afgelopen | Lopend | Toekomstig |
|---|-----|----|-----------|--------|------------|
| 01 | Artist projects | `artist-projects` | – | Wodiwo, NANOCA | Les ami.e.s de la nature, Nektar 7 |
| 02 | Composition & sound design | `composition` | Niemandsland, Angststeen, Met ons komt alles goed, Fonkel, RUIS | ZLDR | RO.MAN |
| 03 | Socio-artistic | `socio-artistic` | River Studio, KoorUnie | Wodiwo + Giorgi Jigania | Vibrations |
| 04 | Contact | `contact` | e-mail oskar.cappon@hotmail.com, Instagram, VI.BE | | |
Lege categorieën tonen geen kop. Werkwijze/Approach is bewust geschrapt.

## Projectpagina's
Elk: label (pijler + Past/Ongoing/Upcoming), grote titel, kernzin, rij met Form/My role/With, beeld, About the work, vorige/volgende binnen de pijler.
Bijzonder:
- `wodiwo.html`: linksblok als **mengtafel** (5 kanalen: live video, Illegaal session, SoundCloud, VI.BE, Instagram; hover = rood + fader omhoog). Linktree: https://linktr.ee/wodiwo
- `zldr.html`: luisterknoppen Zwart, Tot het bot, Andere bocht (Spotify).
- `nanoca.html`: albumhoes Knee-deep into darkness + Spotify-links (album en artiest).
- `angststeen.html`: YouTube-link 48H Film Project.
- `ruis.html`: still + affiche.
- Grijze vakken (`data-picture-slot`): RO.MAN, Vibrations, Nektar 7 hebben nog geen beeld.

## Ontwerp
- Font: Inter Tight (Google Fonts), 400/500/800.
- Kleuren: tekst en lijnen #111111, achtergrond #FFFFFF, beeldvakken #ECECEC, rood #E63B2E alleen voor hover/focus.
- Raster met 1px zwarte lijnen, zwarte balken als sectiekop, labels in kleine hoofdletters.
- Isometrische lijntekeningen als pijler-icoon (inline SVG in de rijkoppen).

## Gedaan (december 2026)
- Mobiel: alle inline stijlen naar `src/assets/site.css` met klassen; rasters responsief (navigatie 2x2, kaarten 1/2/3 kolommen, rijkoppen, mengtafel als verticale lijst, YouTube-blok).
- Gedeelde header/footer via `build.py` (statisch, geen framework).
- Beelden: AVIF + JPEG, `srcset`/`sizes`, breedte/hoogte, `loading="lazy"` behalve het eerste beeld.
- Meta: favicon (svg), Open Graph, canonical, sitemap.xml en robots.txt (met SITE_URL uit de Pages-workflow), 404-pagina.
- Hosting: GitHub Pages via Actions.

## To-do
1. Ontbrekende inhoud: NANOCA-tracklink Miyako Bushi (TODO in src/index.html), beelden RO.MAN / Vibrations / Nektar 7 (`.slot`), fotografen (`[PHOTOGRAPHER]`, `[photographers]`), toestemming deelnemers River Studio / Les ami.e.s de la nature.
2. Eventueel echte audiospelers (SoundCloud/Spotify embed) in de Listen-balk.
3. Eigen domein koppelen (Settings → Pages → Custom domain) en een apple-touch-icon (PNG).
