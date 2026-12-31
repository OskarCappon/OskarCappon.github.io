# Oskar Cappon — portfolio website

> **Vaste regel:** Het enige e-mailadres van Oskar is oskar.cappon@hotmail.com. Gebruik nooit een ander adres, ook niet als placeholder. (Het staat in `src/email.txt`; alle pagina's halen het daar via `{{email}}`.)

Statische portfoliosite van Oskar Cappon (muzikant, componist, sound designer, België). Gebouwd met `build.py` (alleen Python 3, geen packages) en gepubliceerd op GitHub Pages via `.github/workflows/pages.yml`. Zie README.md voor het dagelijkse werk.

## Afspraak: deze repo is de echte versie (sinds 21 december 2026)
- De website in deze repo (Claude Code) is de bron van waarheid. Het design canvas "Oskar Cappon portfolio: Blauwdruk" is alleen een schetsplek voor nieuwe ideeën.
- Wijzigingen gaan altijd van het canvas naar deze repo, nooit terug. Oskar levert ze aan als genummerde wijzigingslijst (checkpoint-bestand) met eventueel een zip met nieuwe beelden.
- Overschrijf deze site nooit met een nieuwe canvas-export of met convert.py. Wat al in de repo staat (bv. teksten, links, toestemmingen) wint als een wijziging uit het canvas ermee botst; meld zo'n botsing aan Oskar.
- Toegepaste wijzigingen: checkpoint 1 + wijzigingen 1–36 (31 december 2026). Volgende opdracht begint bij wijziging 37.

## Doel en publiek
- De site moet overtuigen: **regisseurs en makers** die muziek of sound design bestellen, en **organisaties** die inclusieve, sociaal-artistieke projecten opzetten.
- Taal van de site: **Engels**.

## Vaste regels (niet van afwijken)
- Alleen de naam **Oskar Cappon** op de site. Nooit "vzw Par" of "PAR".
- Schrijf nooit "met en zonder beperking" / "with and without disabilities" / "musicians with disabilities". Spreek altijd over **inclusieve projecten** ("inclusive project", "inclusive music residency").
- Fotocredits staan voorlopig niet op de site (wijziging 31); zet geen placeholders terug. Oskar geeft de namen later. Verzin geen namen.
- Foto's van deelnemers (River Studio, Les ami.e.s de la nature): toestemming is gegeven (december 2026), ze staan online.

## Structuur
```
build.py                       bouwt _site/ (gedeelde head/header/footer, vorige/volgende, <picture>+srcset, sitemap)
src/index.html                 homepage-inhoud (accordeon met 4 rijen)
src/projects/<slug>.html       15 projectpagina's: kopblok (title, pillar, status, lead, - feiten) + inhoud
src/email.txt                  contactadres, ingevuld via {{email}} (niet hardcoden in de html)
src/assets/site.css            alle opmaak, met klassen; mobiel eerst, desktop vanaf 900px
src/assets/site.js             accordeon: één rij open, icoon groeit (via aria-expanded), #hash opent een rij
src/assets/img/                webversies (jpg, -800 varianten) gemaakt door tools/images.sh
src/icons/*.svg                isometrische lijntekeningen van de rijkoppen
images/                        originele foto's (niet gepubliceerd)
design/*.dc.html               bronbestanden uit het Claude design canvas (alleen referentie; convert.py is weg, de html in src/ is de bron)
```
Bouwen: `python3 build.py`; bekijken: `python3 -m http.server 8000 --directory _site`.
Volgorde van projecten (en vorige/volgende) staat in `PILLARS` in build.py.

## Homepage (index.html)
Bovenaan: naam, navigatie ("Work together" opent de Contact-rij), hero "Musician. Composer. Sound designer.", portret, en een **Listen**-balk met 3 tracks: de blauwe knop opent een "Now playing"-rij met de ingebedde speler, de titel linkt naar het platform:
- Wodiwo · Joko Soko → https://soundcloud.com/wodiwo/joko-soko-mp3
- NANOCA · Miyako Bushi → https://open.spotify.com/track/6iQam6PWatmpSbmg7fbT22
- ZLDR · Zwart → https://open.spotify.com/track/3KGvvlV79Vh9dj8QiX2pCP

Rijen (één tegelijk open, standaard 01 open; `index.html#composition` opent rij 02):
| # | Rij | id | Afgelopen | Lopend | Toekomstig |
|---|-----|----|-----------|--------|------------|
| 01 | Artist projects | `artist-projects` | – | Wodiwo, NANOCA | Les ami.e.s de la nature, Nektar 7 |
| 02 | Composition & sound design | `composition` | Niemandsland, Angststeen, Met ons komt alles goed, Fonkel, RUIS | ZLDR | RO.MAN |
| 03 | Socio-artistic | `socio-artistic` | River Studio, KoorUnie | Wodiwo + Giorgi Jigania | Vibrations |
| 04 | Contact | `contact` | tekst links (7/12), grote briefillustratie rechts op #F4F5FB (5/12); e-mail oskar.cappon@hotmail.com, Instagram, VI.BE | | |
Geopende rij: negatieve kop (zwart, witte tekst, grotere letters, geïnverteerd icoon), scrolt naar boven bij openen. Upcoming-balken en -data blauw. Lege categorieën tonen geen kop. Werkwijze/Approach is bewust geschrapt.

## Menu (alle pagina's)
`site_nav()` in build.py maakt het menu met een dropdown per pijler uit `PILLARS` en de projectbestanden (volgorde Past, Ongoing, Upcoming). Een Upcoming-project krijgt zijn datum in het menu via `date:` in het kopblok; houd die gelijk met de datum op de homepagekaart. Muis: hover; touch: eerste tik opent, tweede volgt de link; Escape of tik buiten sluit. Links naast de naam staat Home; op de homepage klapt die alle rijen dicht en scrolt naar boven (`data-home` in site.js).

## Projectpagina's
Elk: label (pijler + Past/Ongoing/Upcoming), grote titel, kernzin, rij met Form/My role/With, beeld, About the work, vorige/volgende binnen de pijler.
Bijzonder:
- `wodiwo.html`: volgorde kop → feiten → foto → About → Highlights → Watch & listen (mengtafel + spelers) → duofoto. **Mengtafel** (5 kanalen; hover = rood + fader omhoog). CH 01–03 springen naar de spelers op de pagina (#play-live, #play-session, #play-soundcloud), VI.BE en Instagram extern. Linktree: https://linktr.ee/wodiwo
- `zldr.html`: Spotify-embeds Zwart, Tot het bot, Andere bocht. Oskar is producer en live-geluidstechnicus; nooit vermelden dat hij de tracks mixte.
- `nanoca.html`: albumhoes + Spotify-embeds (album en artiest).
- `angststeen.html`: YouTube-embed (youtube-nocookie) + link, blok Awards (48HFP Eindhoven 2024).
- `ruis.html`: blok Awards (48HFP Brussels 2026).
- `wodiwo-giorgi-jigania.html`: grote foto + rij van drie (`.wg-photos`), blok Watch met YouTube-video C2_BNcBMb28.
- Spelers (YouTube, SoundCloud, Spotify) zijn knoppen `.facade`; de iframe laadt pas na een klik (site.js), zodat scrollen erboven werkt. Spotify start via de iFrame API meteen na die ene klik; er speelt één Spotify-speler tegelijk. Zet nooit een `<iframe>` rechtstreeks in een projectpagina.
- Blokken Highlights/Awards: rustige stijl (wijziging 24), shortcode `{{star}}` voor het blauwe sterretje.
- `ruis.html`: still + affiche.
- RO.MAN, Vibrations en Nektar 7 hebben bewust geen beeld (grijze vakken verwijderd, december 2026). Een foto toevoegen: zie README.

## Ontwerp
- Font: Inter Tight (Google Fonts), 400/500/800.
- Kleuren: tekst en lijnen #111111, achtergrond #FFFFFF, beeldvakken #ECECEC, koningsblauw #1F2A9C als accent (ster, afspeelknoppen, Upcoming), rood #E63B2E alleen voor hover/focus.
- Raster met 1px zwarte lijnen, zwarte balken als sectiekop, labels in kleine hoofdletters.
- Isometrische lijntekeningen als pijler-icoon (inline SVG in de rijkoppen).

## Gedaan (december 2026)
- Mobiel: alle inline stijlen naar `src/assets/site.css` met klassen; rasters responsief (navigatie 2x2, kaarten 1/2/3 kolommen, rijkoppen, mengtafel als verticale lijst, YouTube-blok).
- Gedeelde header/footer via `build.py` (statisch, geen framework).
- Beelden: JPEG met `srcset`/`sizes` (geen AVIF: sips maakt tegel-AVIF die veel browsers niet tonen), breedte/hoogte, `loading="lazy"` behalve het eerste beeld.
- Meta: favicon (svg), Open Graph, canonical, sitemap.xml en robots.txt (met SITE_URL uit de Pages-workflow), 404-pagina.
- Hosting: GitHub Pages via Actions.

## To-do
1. Fotocredits, zodra Oskar de namen geeft: hero-portret; Wodiwo live (home + wodiwo); ZLDR (home + zldr); KoorUnie (home + koorunie); Giorgi Jigania (home + wodiwo-giorgi-jigania, daar ook drie extra foto's: alternative teKen, trio © Barreteau/Lapasin); les-amies-de-la-nature; footer "Photos: …" (in build.py).
2. Eigen domein koppelen (Settings → Pages → Custom domain) en een apple-touch-icon (PNG).
