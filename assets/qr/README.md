# QR codes

Every RHM QR code follows the same look. Reference: the examples in this folder.

![Navy on white example](rhm-qr-example-navy.png) ![White on Navy example](rhm-qr-example-white-on-navy.png)

Examples: `rhm-qr-example-navy.png`, `rhm-qr-example-blue.png`, `rhm-qr-example-ink.png` (on white), `rhm-qr-example-white-on-navy.png` and `rhm-qr-example-white-on-ink.png`.

## Rules

- **Heavy contrast or a camera won't read it.** Only these pairs are allowed:
  - Navy `#02195C`, RHM Blue `#084FA3` or Ink `#060F1A` on plain white.
  - White on Navy `#02195C` or Ink `#060F1A`.
- **Never use Sky `#52C0E4`, Silver or any light color for a QR code,** on any background. They are too light for cameras.
- **One solid color per code.** No gradients, no black, no mixing colors.
- **Clear margin** of about 4 blocks on every side, in the background color. Never put a code straight on a photo, gradient or line wave. Put it on a solid white, Navy or Ink card.
- **Eyes (the 3 corner squares):** square, not rounded. An outer square ring, a gap in the background color, then a solid square center, all the same color as the code.
- **Blocks:** square, with some ends cut on a slant that leans like the logo's diagonals. No dots, circles or rounded blocks.
- **No logo in the middle.** It hides blocks and makes codes harder to scan.
- **White on dark:** most phone cameras read it, but some older scanner apps don't read light-on-dark codes. When the code is small or the audience may use older phones, use a dark code on white.
- **Size:** at least 1 inch (2.5 cm) wide in print, 150 px on screen.
- **Always test-scan** with an iPhone and an Android before anything goes out.

## Make one

**On your own, no code:** use [QR Code Monkey](https://www.qrcode-monkey.com/). Pick square body and square eye shapes, one allowed color from the rules above, and no logo. Download as PNG or SVG, then test-scan it.

**With code:** `tools/make_qr.py` draws a code in this style. Example, from the `tools/` folder:

```
pip install qrcode cairocffi
python3 -c "from make_qr import draw; draw('https://www.rhmstaffing.net', '#02195C', 'my-qr.png')"
```

It uses high error correction (Q) so the slanted cuts never stop it from scanning. White codes (`'#FFFFFF'`) get a Navy background automatically; for Ink add `bg='#060F1A'`. It refuses Sky.
