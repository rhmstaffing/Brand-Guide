# QR codes

Every RHM QR code follows the same look. Reference: the examples in this folder.

![Navy example](rhm-qr-example-navy.png)

## Rules

- **One solid brand color:** RHM Blue `#084FA3`, Navy `#02195C`, Ink `#060F1A` or Sky `#52C0E4`. No gradients, no black, no mixing colors in one code.
- **Plain white background** with a clear margin of about 4 blocks on every side. Never put the code straight on a photo, gradient or line wave. Put it on a white card instead.
- **Eyes (the 3 corner squares):** square, not rounded. An outer square ring, a white gap, then a solid square center, all the same color as the code.
- **Blocks:** square, with some ends cut on a slant that leans like the logo's diagonals. No dots, circles or rounded blocks.
- **No logo in the middle.** It hides blocks and makes codes harder to scan.
- **Sky is light on white:** print Sky codes larger and test them on a couple of phones. Use Navy, Ink or Blue when the code is small.
- **Size:** at least 1 inch (2.5 cm) wide in print, 150 px on screen.
- **Always test-scan** before anything goes out.

## Make one

`make_qr.py` draws a code in this style. Example:

```
pip install qrcode cairocffi
python3 -c "from make_qr import draw; draw('https://www.rhmstaffing.net', '#02195C', 'my-qr.png')"
```

It uses high error correction (Q) so the slanted cuts never stop it from scanning.
