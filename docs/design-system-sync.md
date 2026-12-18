# Design system sync notes

The design system artifact "RHM Staffing Solutions" in Claude mirrors this repo.

| Design system | This repo |
|---|---|
| `assets/icons/brand/<style>/<color>/<name>.png` (128 px) | `assets/icons/<style>/<color>/128/<name>.png` |
| Logos group | `assets/logo/` |
| Templates group | `templates/` |
| Reference group (QR examples) | `assets/qr/` |
| `offices.md` (office addresses) | `guidelines/content/offices.md` |
| `fonts/` (brand fonts + the Microsoft fonts: Bahnschrift, Segoe UI, Century Gothic) | `fonts/` (brand fonts only. The Microsoft font files stay out of this public repo; they live only in the design system) |
| Motion GIFs group (lighter GIFs only, the design system has a size cap) | the `GIFs` subfolders (all of them; list in `assets/motion/GIFs/README.md`) |

When something changes in one place, update the other.
