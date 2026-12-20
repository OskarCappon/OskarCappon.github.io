# Oskar Cappon — portfolio

Portfoliowebsite van Oskar Cappon (muzikant, componist, sound designer). Statische site, gebouwd met één klein Python-script en automatisch gepubliceerd op GitHub Pages bij elke push naar `main`.

## Lokaal bekijken

```sh
python3 build.py
python3 -m http.server 8000 --directory _site
```
Open daarna http://localhost:8000.

## Waar staat wat

| Pad | Wat |
|---|---|
| `src/index.html` | homepage: hero, Listen-balk, de vier rijen |
| `src/projects/<naam>.html` | één bestand per project |
| `src/email.txt` | het contactadres (één regel); komt overal waar `{{email}}` staat |
| `src/assets/site.css` | alle opmaak (mobiel eerst, desktopraster vanaf 900 px) |
| `src/assets/site.js` | accordeon op de homepage |
| `src/assets/img/` | webversies van de foto's (gemaakt door `tools/images.sh`) |
| `src/icons/` | de lijntekeningen in de rijkoppen |
| `images/` | originele foto's (worden niet online gezet) |
| `build.py` | bouwt `_site/`: gedeelde header en footer, vorige/volgende, `srcset`, lazy loading, sitemap |
| `design/` | bronbestanden uit het Claude design canvas (alleen ter referentie) |

## Een project aanpassen

Elk projectbestand begint met een kopblok en daarna de inhoud:

```html
<!--
title: Fonkel
pillar: composition
status: Past
lead: Instrumental music for an art installation ...
- Form: Art installation
- My role: Instrumental music
- With: Fauve Villez and Jules Polfliet
-->
<div class="media"><figure class="fig"><img src="assets/img/fonkel.jpg" alt="..." class="r-21x8"></figure></div>
<section class="about"><h2 class="label">About the work</h2><div class="about-text"><p>...</p></div></section>
```

- `pillar`: `artist-projects`, `composition` of `socio-artistic`.
- Regels met `- ` worden de feitenrij (Form / My role / With / When …).
- De volgorde van projecten (en dus vorige/volgende) staat in `PILLARS` bovenaan `build.py`. Een nieuw project: bestand toevoegen, slug in `PILLARS` zetten, en een kaart op de homepage (`src/index.html`).

## Een foto toevoegen of vervangen

1. Zet de originele `.jpg` in `images/` met een leesbare naam (`ro-man.jpg`).
2. Draai `sh tools/images.sh` (macOS). Dat maakt JPEG-versies (groot en 800 px) in `src/assets/img/`.
3. Gebruik hem als `<img src="assets/img/ro-man.jpg" alt="...">`. `build.py` maakt er zelf een `<picture>` van met `srcset`, breedte/hoogte en lazy loading.
4. RO.MAN, Vibrations en Nektar 7 hebben nog geen foto: zet zo'n figuur in een `<div class="media">…</div>` boven "About the work".

Beeldverhoudingen: `r-4x5`, `r-4x3`, `r-1x1`, `r-16x9`, `r-21x8`; zonder klasse behoudt de foto zijn eigen verhouding.

## Shortcodes

`{{email}}` contactadres · `{{play}}` afspeelicoon · `{{mark}}` het sterlogo · `{{wave:1.3}}` golfvorm in de Listen-balk · `{{icon:contact}}` lijntekening uit `src/icons/`.

## Publiceren

Push naar `main`. De workflow `.github/workflows/pages.yml` bouwt de site en zet hem op GitHub Pages (Settings → Pages → Source: GitHub Actions). Een eigen domein stel je in bij Settings → Pages → Custom domain.
