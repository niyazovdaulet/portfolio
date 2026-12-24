# Portfolio — Daulet Niyazov

Static portfolio site for **Daulet Niyazov**, mobile developer (iOS · Flutter), Warsaw.

**Live:** https://niyazovdaulet.github.io/portfolio/

Three files do the work: `index.html`, `assets/css/site.css`, `assets/js/site.js`.
No framework, no build step, no dependencies, no analytics.

## Run locally

```bash
python3 -m http.server 8080
```

Then open http://localhost:8080.

## Deploy

GitHub Pages serves `main` from the repo root.

```bash
git add -A && git commit -m "Update portfolio" && git push
```

**Cache busting:** `index.html` loads `site.css?v=N` and `site.js?v=N`, and the files in
`assets/media/` carry `?v=N` too. Bump every `N` in `index.html` whenever you change CSS, JS
or a video — otherwise returning visitors keep the old copy.

## How the page is built

| Section | What it is |
|---|---|
| Hero | Name, positioning, status, and a device playing the Just To Study App Store preview |
| Ledger | Six factual rows: stores, platforms, languages, stack, release work, location |
| Theaters 01–05 | Full-bleed dark case studies — Just To Study AI, JTS Admin, AnotherLife, Friscora, Family |
| Index | `<details>` rows for the smaller builds, each with screenshots |
| Craft | Ship · Build · Design · Operate, with concrete receipts |
| Path | Career, from compliance and QA into mobile |
| Contact | Email, links, CV |

**Accent tuning.** Each theater carries its own `--accent` and `--ground` as inline custom
properties. `site.js` watches which theater covers the top strip of the viewport and copies
those values onto `:root`, so the masthead, progress bar and links retune to the app you are
reading about, then revert to the default vermilion on the paper sections.

**The reel.** Each theater pairs a column of narrative "beats" with a sticky device. An
IntersectionObserver picks the beat nearest the middle of the viewport and cross-fades the
device to that beat's `data-shot`. On narrow screens the device pins to the top instead and
the beats scroll underneath it. The `data-shot` value must match a `data-i` on an `<img>` or
`<video>` inside `[data-stage]` — if it doesn't, nothing switches and nothing breaks.

Reduced motion is honoured: reveals, parallax and cross-fades stop, but the sticky layout
stays, because layout is not motion.

## Assets

Everything served is already resized and compressed; nothing here is a source file.

```
assets/
  css/site.css
  js/site.js
  cv.pdf                    # replace when the CV changes
  img/
    icons/*.png             # app icons, 192px
    portrait.jpg
    shots/<project>/NN.jpg  # screenshots, 820–900px wide, JPEG q78
  media/
    jts-preview.mp4         # App Store preview, cropped to the screen, 540px, muted
    *-demo.mp4              # app walkthroughs, 540px, muted
    *-poster.jpg            # poster frames
```

Total payload is about 3.7 MB, most of it the three videos.

### Refreshing a screenshot

```bash
sips -Z 820 -s format jpeg -s formatOptions 78 new.png --out assets/img/shots/filmly/01.jpg
```

### Refreshing a video

```bash
ffmpeg -i source.mov -an -vf "scale=540:-2" -c:v libx264 -crf 30 -preset slow \
  -movflags +faststart assets/media/example-demo.mp4
ffmpeg -ss 2 -i assets/media/example-demo.mp4 -frames:v 1 -q:v 5 assets/media/example-poster.jpg
```

An App Store preview video usually has the app's marketing frame and headline around the
screen. Crop that off before using it inside the CSS device, or you get a phone inside a phone.

## Screenshots

Every screenshot is regenerated from the source projects by
`scripts/build-shots.py`, which crops the phone screen out of captures that bake in a
device bezel or the simulator's window chrome, resizes, and writes progressive 4:4:4 JPEG.
Three sizes, chosen by where the image is used:

| Use | Width | Why |
|---|---|---|
| Reel frames inside the CSS device | 440 px | the frame never shows more than ~172 px CSS |
| AnotherLife gallery | 760 px | these are also the lightbox source |
| Collapsed index rows | 390 px | small thumbnails behind a `<details>` |

**No drawn Dynamic Island.** The CSS device used to paint its own island pill on top of the
screen. Every screenshot already has a real one, and on the shots whose status bar had been
cropped away the drawn pill floated over app content and read as a fake phone. The frame now
contributes only the body and the bezel; the island comes from the capture. That makes the
crop boxes above load-bearing: a screenshot used inside the frame must include its own status
bar.

**Do not put `loading="lazy"` on a reel frame.** Those images are revealed by a JavaScript
class toggle, not by scrolling, so the browser's lazy heuristic has no idea they are about to
be shown and the device renders empty until the fetch lands. Lazy loading is correct only for
the gallery and the collapsed index rows, which are revealed by scrolling and by opening a row.

## Known gaps

- **Café Storefront** (`xcode/personal/CoffeeApp`) is on the CV — a SwiftUI storefront with an
  Apple Pay checkout over a FastAPI/Postgres backend he wrote himself — but is not on the site
  yet. It is the only CV project with no section here.
- **JTS Admin** has no screenshots, so its section is copy and spec only. Captures of the CRM
  board and a role home are coming; the owner asked to be left alone while developing it.
- **Family**'s four screenshots come from the app's own screenshot mode, not a real account:
  `xcrun simctl launch <device> daukas-personal.Family -demoMain -demoLanguage en`, which seeds
  the preview couple and every add-on list with no network and no sign-in. The originals and the
  full method are in `design/portfolio/` in the Family project. Memory captions and list items
  stay Russian because the fixtures are written that way; only the chrome is English.
- Family's demo photos need a workaround. `Memory.swift` points them at plain Unsplash URLs, but
  `MemoryPhotoView` loads through `StorageImage`, whose `PrivateImageStore.bucketAndPath()` only
  resolves Supabase `object/<bucket>/…` URLs and returns nil for anything else — so every demo
  photo fails and the hero mosaic renders placeholders. The shots were taken after pre-seeding
  the on-disk cache it checks first. **That is a bug in the app's own demo path**, worth fixing
  there with a `#if DEBUG` URLSession fallback; nothing about it is the portfolio's problem.

## Content accuracy

Everything on the page is checked against the repositories and the CV. No traffic or revenue
figures are claimed. Friscora is described as rule-based rather than AI-powered, matching its
own README. Just To Study AI is published by Just To Study; the page says so in the footer.

Release dates and store availability come from the iTunes lookup API rather than memory:

```bash
curl -s "https://itunes.apple.com/lookup?bundleId=daukas-personal.Friscora&country=pl"
```

No version number is printed anywhere, because the store and the repositories disagree about
which version is current for both Friscora and Just To Study AI.

## License

Site content © Daulet Niyazov. Screenshots are from apps he built.
