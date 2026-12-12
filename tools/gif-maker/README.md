# GIF maker

Python scripts that render the animated GIFs. Each one is saved in the `GIFs` folder next to static files of the same kind (see `assets/motion/GIFs/README.md`). Run them from the repo root.

| Script | Makes |
|---|---|
| `backgrounds.py` | Brand backgrounds: signature ribbon, living gradient, light ribbon, fluted glass, glass bars, talent network, sonar rings |
| `grain.py` | Grain gradients (`grad:`) and line ribbon backgrounds (`rib:`) |
| `elements.py` | Loader rings, divider, pulse dot, chevrons, glass lens, stacked slabs, wipe |
| `more.py` | Newer elements, state tiles, office cities, tagline, Now Hiring story |
| `icons.py` | The 17 animated Lucide icons, light and dark |
| `graphics.py` | Infographics (numbers, how it works, industries, offices) and graphics (logo reveal, Now Hiring, icon pulse, email banner) |
| `lib.py` | Shared colors, fonts, the ribbon, the moving gradient and the GIF encoder |

Examples:

```
python3 tools/gif-maker/backgrounds.py signature_ribbon
python3 tools/gif-maker/grain.py rib:double grad:navy_sky
python3 tools/gif-maker/icons.py bell
```

No name renders everything in that script.

Needs: `pip install numpy opencv-python pillow cairocffi cairosvg svgpathtools`, `ffmpeg` and `gifsicle` on the path, and `npm i lucide-static@0.460.0` in the repo root for the icons.

Rules built in: only brand colors, logo files placed as-is, loops close with no visible jump, text plays in, holds and fades before the loop restarts.
