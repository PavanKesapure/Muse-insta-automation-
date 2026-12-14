# Art stack WITHOUT Antigravity (set up 2026-12-14, quota exhausted ~158h)

## Chosen stack (hybrid, in priority order)
1. **Muse native image generation** (`media.generate_image`) — PRIMARY hero art.
   Verified 2026-12-14: cut-paper Paper Robot hero at full poster quality,
   mascot bible followed (boxy cream robot, bulb antenna, yellow/red chest),
   textless, no watermark. Scheduled runs are agent runs, so they can call
   this tool directly. Max 4 images per message — plan 2-3 per carousel/reel
   (cover hero, scene, CTA), different art per account (anti-sameness).
   Prompt recipe: "vertical 4:5 [or 9:16] cut-paper collage, no text/letters/
   logos, [mascot bible], [topic metaphor scene], subject in LOWER half,
   empty cream space at top for headline, halftone dots, torn edges".
   If subject sits too high, pad top with Pillow cream canvas (proof method).
   Always view the image before use; regenerate garbled text/logos/drift.
2. **Local SVG library** (`svg/`, our own code-drawn art, MIT with repo) —
   mascot poses (wave/point/celebrate/think), props (star, bulb, scissors,
   chart, phone, magnifier, train, torn bill, rocket, gear), scenes
   (halftone cream, burst yellow, noir board). Regenerate: `python3
   make_svg_library.py`. Renderer supports .svg art (mime fix 2026-12-14).
   Zero quota, zero wait — use for mascot strips, badges, scene backdrops.
3. **CSS scenes** in renderer (window/terminal/chat/meter/timeline/mockups)
   + Pillow for padding/compositing/texture.
4. **Art bank** (`bank/`): approved generated art reused with different crops
   only as fallback; never same crop twice, never other account's art.
5. **Antigravity**: OPTIONAL only when quota returns. Never block on it.
6. **unDraw** (undraw.co/license): free commercial, no attribution — backup
   illustrations only, download per use; do NOT commit packs to repo
   (license forbids redistribution/competing service/AI training).

## Rejected (honest verdicts, researched 2026-12-14)
- **Local diffusion**: SDXL CPU needs ~10-15GB RAM + 10-30min/image;
  Flux int4 ~30GB RAM. VM has 7.8GB total, Chatterbox already peaks 5.5GB.
  Turbo distilled models fit but quality/mascot consistency far below hero
  standard. NOT viable.
- **Pollinations free**: 768px cap, logo watermark on free tier, 1 req/45s,
  commercial use conditional per model license, no uptime guarantee.
  Watermark alone disqualifies poster covers.
- **Stock photos**: off-brand vs cut-paper identity; only as reference.

## Workflow per carousel/reel
Concept+metaphor -> Muse hero art (2-3, textless, lower-half subject) ->
view/verify -> SVG mascot/props + CSS devices -> render -> QA lint ->
contact sheet view -> publish self-recheck. Fallback chain: Muse art ->
SVG scene + mascot -> art bank crop. Plain cover still BANNED.
