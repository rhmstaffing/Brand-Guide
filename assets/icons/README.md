# RHM brand icons

77 icons in 4 styles x 4 colors x 3 sizes. Use these before any other icon.

## Styles

| Style | Folder | Use for |
|---|---|---|
| Line | `line/<color>/<size>/` | Dense lists, small sizes, light layouts |
| Solid circle | `solid-circle/<color>/<size>/` | Heroes, dark bands, social graphics |
| Solid square | `solid-square/<color>/<size>/` | Heroes, dark bands, feature rows |
| Tinted square | `tinted-square/<color>/<size>/` | Light layouts, cards, one-pagers |

Colors: `blue` (#084FA3), `navy` (#02195C), `sky` (#52C0E4), `white`. Use `white` only on dark or photo backgrounds. Sizes: `128`, `512`, `1024` px (use 512 or 1024 for print).

Rules: pick one style per piece and don't mix styles in one row. Use the brand color of the surface (blue or navy on light, sky or white on dark).

## Icons by group

| Group | What it covers | Icons |
|---|---|---|
| **benefits** (7) | Contractor benefits | `dental`, `dependents`, `discounts`, `eap`, `medical`, `vision`, `weekly-pay` |
| **careers** (9) | Careers at RHM and internal hiring | `401k`, `bonus`, `certification`, `commission`, `fast-track`, `flexible-schedule`, `incentive-trips`, `top-performer`, `training` |
| **client** (12) | Client value and services | `benchmarks`, `compliance`, `conversion`, `direct-hire`, `partnership`, `payroll`, `quick-turnaround`, `retention`, `scale`, `talent-search`, `time-to-fill`, `workforce` |
| **contact** (11) | Contact and social | `calendar`, `email`, `facebook`, `instagram`, `linkedin`, `location`, `mobile`, `phone`, `qr-code`, `text`, `website` |
| **culture** (10) | Teamwork, leadership, growth and company culture | `celebration`, `community`, `development`, `goals`, `growth`, `ideas`, `leadership`, `mentorship`, `recognition`, `teamwork` |
| **industry** (22) | Industries we staff | `architecture-construction`, `automotive`, `electrical`, `embedded-engineering`, `energy`, `engineering`, `food-production`, `forklift`, `healthcare`, `information-technology`, `life-sciences`, `light-industrial`, `machining`, `maintenance`, `manufacturing`, `office-administrative`, `pharmaceuticals`, `quality-control`, `skilled-trades`, `transportation`, `warehouse`, `welding` |
| **screening** (6) | How we screen | `background-check`, `drug-test`, `interview`, `orientation`, `phone-screen`, `references` |

File name = `<group>-<icon>.png`, for example `assets/icons/tinted-square/blue/512/culture-teamwork.png`.

## How they are built

Every icon is a [Lucide](https://lucide.dev) outline icon (lucide-static 0.460.0, 2px stroke, round caps):
- Line: the icon in the brand color, 84% of the canvas, centered.
- Solid circle / solid square: a full brand-color shape with the icon at 50% in white (navy on sky and white).
- Tinted square: the brand color at 15% opacity with the icon at 50% in the brand color.
- Squares use a corner radius of 18.75% of the size.

To add an icon: pick a Lucide name, add it to `tools/icon_list.py`, and run `tools/make_icons.py` from the repo root (needs `pip install cairosvg pillow numpy` and `npm i lucide-static@0.460.0`). That keeps every new icon identical in weight and spacing to the set.

| File name | Lucide icon | |
|---|---|---|
| `benefits-dental` | `smile` |  |
| `benefits-dependents` | `users-round` |  |
| `benefits-discounts` | `tag` |  |
| `benefits-eap` | `life-buoy` |  |
| `benefits-medical` | `heart-pulse` |  |
| `benefits-vision` | `eye` |  |
| `benefits-weekly-pay` | `wallet` |  |
| `careers-401k` | `piggy-bank` |  |
| `careers-bonus` | `gift` | new |
| `careers-certification` | `badge-check` | new |
| `careers-commission` | `circle-dollar-sign` |  |
| `careers-fast-track` | `rocket` |  |
| `careers-flexible-schedule` | `calendar-clock` | new |
| `careers-incentive-trips` | `plane` |  |
| `careers-top-performer` | `trophy` | new |
| `careers-training` | `graduation-cap` |  |
| `client-benchmarks` | `chart-column` |  |
| `client-compliance` | `shield-check` |  |
| `client-conversion` | `user-plus` |  |
| `client-direct-hire` | `file-pen-line` | new |
| `client-partnership` | `heart-handshake` | new |
| `client-payroll` | `banknote` | new |
| `client-quick-turnaround` | `timer` | new |
| `client-retention` | `repeat` |  |
| `client-scale` | `trending-up` |  |
| `client-talent-search` | `user-search` | new |
| `client-time-to-fill` | `clock-4` |  |
| `client-workforce` | `building-2` | new |
| `contact-calendar` | `calendar-days` | new |
| `contact-email` | `mail` |  |
| `contact-facebook` | `facebook` | new |
| `contact-instagram` | `instagram` | new |
| `contact-linkedin` | `linkedin` | new |
| `contact-location` | `map-pin` |  |
| `contact-mobile` | `smartphone` | new |
| `contact-phone` | `phone` |  |
| `contact-qr-code` | `qr-code` | new |
| `contact-text` | `message-square-text` | new |
| `contact-website` | `globe` | new |
| `culture-celebration` | `party-popper` | new |
| `culture-community` | `hand-heart` | new |
| `culture-development` | `book-open` | new |
| `culture-goals` | `target` | new |
| `culture-growth` | `sprout` | new |
| `culture-ideas` | `lightbulb` | new |
| `culture-leadership` | `flag` | new |
| `culture-mentorship` | `messages-square` | new |
| `culture-recognition` | `award` | new |
| `culture-teamwork` | `handshake` | new |
| `industry-architecture-construction` | `hard-hat` |  |
| `industry-automotive` | `car` | new |
| `industry-electrical` | `zap` | new |
| `industry-embedded-engineering` | `cpu` |  |
| `industry-energy` | `battery-charging` | new |
| `industry-engineering` | `drafting-compass` |  |
| `industry-food-production` | `wheat` | new |
| `industry-forklift` | `forklift` | new |
| `industry-healthcare` | `stethoscope` | new |
| `industry-information-technology` | `laptop` | new |
| `industry-life-sciences` | `flask-conical` |  |
| `industry-light-industrial` | `package` |  |
| `industry-machining` | `cog` | new |
| `industry-maintenance` | `hammer` | new |
| `industry-manufacturing` | `factory` |  |
| `industry-office-administrative` | `briefcase` | new |
| `industry-pharmaceuticals` | `pill` | new |
| `industry-quality-control` | `clipboard-check` | new |
| `industry-skilled-trades` | `wrench` |  |
| `industry-transportation` | `truck` | new |
| `industry-warehouse` | `warehouse` | new |
| `industry-welding` | `flame` | new |
| `screening-background-check` | `file-search` | new |
| `screening-drug-test` | `test-tube-diagonal` | new |
| `screening-interview` | `users` |  |
| `screening-orientation` | `clipboard-list` |  |
| `screening-phone-screen` | `phone` |  |
| `screening-references` | `user-check` |  |
