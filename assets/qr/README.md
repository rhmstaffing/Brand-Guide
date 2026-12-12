# QR codes

Every RHM QR code follows the same look. Reference: the examples in this folder.

![Navy example](rhm-qr-example-navy.png) ![Sky on Navy example](rhm-qr-example-sky.png)

Examples: `rhm-qr-example-navy.png`, `rhm-qr-example-blue.png`, `rhm-qr-example-ink.png` (all on white), `rhm-qr-example-sky.png` (Sky on Navy) and `rhm-qr-example-sky-on-ink.png` (Sky on Ink).

## Rules

- **One solid brand color:** RHM Blue `#084FA3`, Navy `#02195C`, Ink `#060F1A` or Sky `#52C0E4`. No gradients, no black, no mixing colors in one code.
- **Background:** Blue, Navy and Ink codes go on plain white. **Sky codes always go on a dark background (Navy or Ink), never on white or gray.** Keep a clear margin of about 4 blocks on every side. Never put a code straight on a photo, gradient or line wave. Put it on a solid white card (or a solid Navy or Ink card for Sky).
- **Eyes (the 3 corner squares):** square, not rounded. An outer square ring, a gap in the background color, then a solid square center, all the same color as the code.
- **Blocks:** square, with some ends cut on a slant that leans like the logo's diagonals. No dots, circles or rounded blocks.
- **No logo in the middle.** It hides blocks and makes codes harder to scan.
- **Sky is a light code on a dark card:** most phone cameras read it, but some older scanner apps don't read light-on-dark codes. Test Sky codes on a couple of phones, iPhone and Android. Use Navy, Ink or Blue on white when the code is small or the audience may use older phones.
- **Size:** at least 1 inch (2.5 cm) wide in print, 150 px on screen.
- **Always test-scan** before anything goes out.

## Make one

`tools/make_qr.py` draws a code in this style. Example, from the `tools/` folder:

```
pip install qrcode cairocffi
python3 -c "from make_qr import draw; draw('https://www.rhmstaffing.net', '#02195C', 'my-qr.png')"
```

It uses high error correction (Q) so the slanted cuts never stop it from scanning. Sky codes get a Navy background automatically. For Sky on Ink add `bg='#060F1A'`.
