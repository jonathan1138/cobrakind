# CK basket

The empty-basket picture (JD, Dec 14). The logo's market rows bent into a bowl basket (4 rows, tapered, tipped up at the ends), a gold-and-blue rim, a grey foot and a handle. The logo's own snake rises out of it: the handle crossing in front of its neck, through the gap and behind its head (head drawn again on top, clipped along the back of the head), its head resting on the blue sellers' rim. Colours are the logo's theme variables. In the app it is `CKBASKET` (ids CLIPa / CLIPh renamed per copy by `ckMarkSm()`). `gen.py` rebuilds it from the header mark (`/tmp/ckmark.svg` = the `#hamb svg.ckmark` markup).

Built with `python3 gen.py 15 1` (handle depth 15, snake lowered 1 unit so its mouth touches the blue rim).

## Variants (Dec 14)
`variants/` has every basket (deep bowl + handle = live, snake in a basket, deep bowl, woven, woven + handle), each facing right (head on the blue sellers' rim) and left (head on the gold buyers' rim; only the snake is mirrored, the board keeps gold left and blue right). `sheet.png` shows them all, dark and light. Rebuild with `gen_variants.py`.

`variants/ck-logo-faces-left.svg`: the CK logo with only its snake mirrored (board keeps gold left, blue right). `basket-and-logo.png`: the right-facing basket and the left-facing logo side by side, facing each other, dark and light.
`logo-and-basket.png`: the other way round, the CK logo facing right and the basket facing left, face to face, dark and light.

## Matched to the logo (Dec 14)
`variants/deep-bowl-handle-faces-{left,right}-logo-height.svg`: the basket built to stand beside the CK logo. The snake is the logo's own size at the logo's own height (no shift), the rim drops to y 20 so the mouth still touches it, and three rows (spacing 9.9) bring the foot down to the logo's bottom. Both drawn in viewBox `-3.5 -4.6 69 63`, the same as the logo copy in `logo-and-basket-matched.png`, so they line up when shown at the same size.
