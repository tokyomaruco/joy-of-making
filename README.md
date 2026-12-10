# D. — The Joy of Making

Personal portfolio site (prototype). Visual-first, playful interactions, EN / JA.

**제작 과정과 시행착오:** [docs/PROCESS.md](docs/PROCESS.md) · **작품 이미지 제작 가이드:** [docs/IMAGE-PROMPTS.md](docs/IMAGE-PROMPTS.md)

## Folders

| Folder | What it is |
|---|---|
| `site/` | The one-page portfolio (`index.html`) and the About page (`about.html`). Open `site/index.html` in a browser, or serve the folder. |
| `site/photo/` | Placeholder photo mockups used in the gallery (Unsplash photos with placeholder UI composited in). |
| `site/img/` | Original work images exported from the old Figma portfolio (kept for reference). |
| `site/mock/` | Earlier graphic mockups (kept for reference). |
| `hero-concepts/` | Hero concepts A–J, switchable with the tabs in `hero-concepts/index.html`. |
| `assets/models/` | 3D assets (.glb), compressed for the web. |
| `assets/unsplash/` | Original Unsplash photos used for the mockups (free under the Unsplash License). |
| `docs/` | Process notes (`PROCESS.md`) and screenshots. |
| `incoming/` | **Drop new images here** (e.g. images made in ChatGPT). See below. |

## Adding new images (e.g. from ChatGPT)

1. Make the image and download it.
2. On GitHub, open the `incoming/` folder → **Add file → Upload files** → commit.
3. Name the file after where it goes:

| Use | Name | Size / ratio |
|---|---|---|
| Gallery card | `<work-id>-cover.jpg` | 4:3, 1600×1200 |
| Detail image 1, 2… | `<work-id>-01.jpg`, `<work-id>-02.jpg` | landscape ≥ 2400 px wide, or portrait ~1200×1600 |
| Hero / other | any clear name, e.g. `hero-character-01.png` | — |

Work ids: `oneai`, `autolp`, `choinori`, `jinslab`, `aibo`, `medical`, `nhn`, `atomico`, `aws`, `hangame`, `comicolive`, `happyfuku`, `wefamily`, `poster`, `lastmtg`, `comicosym`.

Images are compressed to WebP and moved into place when the site is updated.

## Editing text

All work titles, years, roles and descriptions live in one `CH = [...]` data block in `site/index.html` (search for `const CH`). About-page copy is in the `DO`, `STEPS` and `XP` arrays in `site/about.html`.
