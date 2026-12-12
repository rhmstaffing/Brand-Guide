# Tools

Scripts that make brand assets. Run them from the repo root unless noted.

| Script | What it makes | Needs |
|---|---|---|
| `make_icons.py` | Every brand icon in `assets/icons/` (4 styles, 4 colors, 3 sizes). Run `python3 tools/make_icons.py culture-teamwork` to rebuild one icon, or no name to rebuild all. | `pip install cairosvg pillow numpy` and `npm i lucide-static@0.460.0` in the folder you run it from |
| `icon_list.py` | The list of icon names and the Lucide icon each one uses. Add new icons to `NEW`. | |
| `make_qr.py` | A QR code in the RHM style (see `assets/qr/README.md`). White codes get a Navy background automatically. It refuses Sky. | `pip install qrcode cairocffi` |
| `gif-maker/` | The animated GIFs (each saved in its `GIFs` folder). See `tools/gif-maker/README.md`. | `pip install numpy opencv-python pillow cairocffi cairosvg svgpathtools`, ffmpeg, gifsicle |
