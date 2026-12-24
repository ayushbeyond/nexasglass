# Nexas Glass

Static site: the main site (`/`, dark, for interiors), Corporate (`/corporate/`, blue and white, for projects), 13 product pages and 3 guides. The two looks are the `.studio` and `.corp` themes at the end of `assets/css/site.css`. Works from any domain or subfolder.

## Change something

1. Edit `src/config.json` (WhatsApp, email, address, social links, domain, analytics) or the copy in `src/content.py`. Page layouts are in `src/build.py`.
2. Run `python3 src/build.py` (needs Python 3 and Pillow).
3. Commit and push.

- `whatsapp`: country code and number, e.g. `919876543210`. Until it is set, WhatsApp opens with the message and asks who to send it to.
- `base`: the live address, https://nexasglass.com/. Update it when the domain changes, so canonical links, the sitemap and share images are right.
- Photos: put masters in `src/img/`, then run `python3 src/images.py name` to make the AVIF and WebP sizes.

Do not edit the generated `.html` files by hand; the next build replaces them.

Fonts: Forum, Jost and Hanken Grotesk (SIL Open Font License). Smooth scroll: Lenis (MIT).

## Brochures

`/seamless-luxury/` (dark), `/corporate/profile/` and `/corporate/windows/` (blue). Copy and layout are in `src/brochures.py`.
They are hidden from Google until the claims are confirmed. Set `"brochures_live": true` in `src/config.json` and rebuild to list them.
The window and door pictures are 3D renders. The Blender scripts are in `src/render/` (`pip install bpy`).
