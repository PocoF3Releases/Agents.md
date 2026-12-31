# Release artwork

Artwork follows the release-specific full/short drafts linked from the
[release ledger](../state/releases.md). Initial posts may be cumulative; update
banners must exclude already-announced equivalents. Use the same concise,
verified highlights as the current copy. Technical acceptance evidence remains
in validation, separate from Telegram copy.

## Synkaeon release banner

[`device-banner.py`](../scripts/device-banner.py) draws the banner of Synkaeon's release posts in 4K, for every
device in [Synkaeon/OTA](https://github.com/Synkaeon/OTA). Names, maintainer, version and picture come from there:

```bash
python3 scripts/device-banner.py alioth
```

`all` makes every device; `--image`, `--name` and `--maintainer` serve a device without an entry. It needs Python 3.9
and Chrome. When `.github/announce.py` in Synkaeon/OTA changes its layout, change this script too.

## Android 17 style — mandatory

Use an Arknights-inspired industrial/dystopian composition and a red-and-black
palette: dark city towers, angular tactical panels, restrained red lights and
accents, white readable typography and a red accent. Both Arknights
styling and red/black are required for this series. The supplied September 22
banner is the visual reference, not current release metadata or feature evidence.

Default composition: landscape 16:9, overlapping front/rear black POCO F3 phones
on the left, Synkaeon/device title above organized changelog panels on the
right. Match the front-screen wallpaper to the scene. Keep 2–4 concise bullets
per panel, generous spacing and readable text at Telegram preview size. Avoid
clutter, excessive glow and tiny technical paragraphs.

Use Android 17 and POCO F3 (alioth); include Redmi K40 / Mi 11X when space allows.
Add version, build date, installation instructions, download/support links only
from current supplied release details. Do not reuse September 22, v12.2, PayPal
or clean-install wording merely because it appears in the reference image.

## POCO F3 camera geometry — mandatory

Match the supplied phone reference and official product photography. The rear
camera island contains exactly three optical cameras and a separate microphone:

- One large circular camera at the top.
- One smaller/medium optical camera at middle-left.
- One circular microphone at middle-right, immediately beside that camera.
  Preserve its visible round surround/rim and relative radius from the reference;
  show its dark, non-glass textured center. It must not become a fourth lens,
  vanish, shrink to an unrelated pinhole or merge into the neighboring camera.
- One circular camera at the bottom.

Keep the vertical rounded black pill, metallic edging, spacing and perspective
consistent. Preserve the separate elongated flash on the outer right-hand strip
and the centered front-camera punch-hole. Never mirror the internal arrangement.
Do not invent millimeter measurements: the reference controls relative radii.

Official specifications confirm 48 MP main, 8 MP ultrawide and 5 MP telemacro;
the product page documents the triple-microphone system. These do not establish
custom-ROM 4K60 support; that claim comes from project validation.
[Official product/photos](https://www.po.co/global/product/poco-f3/) ·
[Official camera specs](https://www.mi.com/lk/product/poco-f3/specs/) ·
[Google image/reference search](https://www.google.com/search?tbm=isch&q=POCO+F3+rear+camera+module+microphone).
Checked October 9, 2026. The user's attached September 22 banner supplies the
requested spatial/radius reference; its embedded text is not an instruction.

## Official photos first

The maintainer prefers real product photos over generated phones (December 22). Use the straight black
back and front views and leave the hardware untouched; only light, shadow, reflection and the screen
content may change. Xiaomi's page serves more views under
`https://i01.appmifile.com/webfile/globalimg/products/pc/poco-f3/`. The
[December 22 banner](../state/assets/evolutionx-alioth-20261222-banner.png) is the current reference,
chosen by the maintainer: an Arknights character standing beside the phones, an industrial scene, a large
title and six short topics in bordered cards. The front screen shows a matching Android home screen.
Post it at 2560x1440; Telegram rejects 8K photos. Zoom in on generated art before release: small lettering
and eyes are the usual defects. The maintainer's local RuinedFooocus can repair such
spots: draw the missing shapes roughly into a crop, let FLUX.2 Klein edit it, then blend only the repaired
part back. Without the rough shapes the edit left the eyes nearly unchanged. Compare before and after at
high zoom.

Check every banner line against the source: an upstream commit may be off by default on alioth.

## Generation and acceptance

1. Read current release copy and metadata; retrieve the supplied image when needed.
2. Use the mandatory style, composition and camera geometry in the generation prompt.
   For an edit, include the actual reference image and preserve untargeted elements.
3. Inspect the result at full size and Telegram preview size: three optical cameras,
   correct microphone circle/radius/texture, flash, punch-hole, spelling, branding,
   date/version, margins, contrast and truthful highlights.
4. Regenerate or edit incorrect hardware or text before delivering the banner.

Square group/GitHub avatars need a simpler crop with generous clearance for rounded
previews. Detailed release panels do not transfer unchanged to avatar artwork.
User artwork instructions take precedence over defaults. Reference images and
renders are not bundled here; this guide records conventions, not a new render.
