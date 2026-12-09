# Cobra logo, round 23 (licensed head)

Scripts only. They rebuild the logo from the licensed VectorStock file 56905917 (Pro license, bought by JD on 2026-12-09).
The VectorStock source files and anything traced from them (`snake.json`, the logo SVGs) are kept out of this repo:
the license covers using the art in our logo, not sharing the source.

- `build.py <vectorstock.svg> snake.json`: removes the stripes and tongue, retraces the body, fills the snout notch and keeps it as the far eye.
- `logo2.py`: bars (gap, angle) and themes. `bodies.py` / `wrap.py`: coil body behind the block, tail wrapped over the 3rd green bar.
- `glint.py`: eye colour and glint. `flip.py`: pre-flip maths for light mode (`pre(shown)`).

Current pick (not in the app yet): 4 deg block, coil, tail over row 3, abyss light #1A7F96 (dark) / abyss #155E75 (light),
deep abyss eyes #06262E with dot glint #4F5A66, oxblood sell tips #6D1A1F in light. Header size still needs a simpler mark.
