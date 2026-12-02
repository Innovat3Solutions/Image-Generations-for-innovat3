# ZipPilot Ad Templates

Editable HTML ad templates for the advertiser-recruitment campaign. Every ad shares one
locked design system (`base.css`) — real logo file, live text, accurate claims — so you can
change a headline, price, niche, or ZIP count by editing text, not regenerating images.

## The 10 ads

| File | Angle | Format |
|---|---|---|
| `ad01_what_is_zippilot.html` | What ZipPilot is — 3-step explainer | 1080×1080 |
| `ad02_cost_split.html` | $4,000+ solo mail vs from $350/mo | 1080×1080 |
| `ad03_exclusivity.html` | Only ONE plumber per ZIP (swap niche per campaign) | 1080×1080 |
| `ad04_spot_board.html` | 16 exclusive spots, one per industry | 1080×1080 |
| `ad05_qr_tracking.html` | Trackable mail — QR is real and scannable → TheZipPilot.com | 1080×1080 |
| `ad06_ltv_math.html` | One $2,500/yr client vs $1,050 3-month campaign | 1080×1080 |
| `ad07_community.html` | Support Local / community angle | 1080×1080 |
| `ad08_own_your_zip.html` | Market Leader $999/mo + multi-ZIP 50% off | 1080×1080 |
| `ad09_reach.html` | 10,000 neighbors (Stories/Reels portrait) | 1080×1350 |
| `ad10_pricing.html` | Three pricing tiers ($350/$600/$999) | 1080×1080 |

## Rendering PNGs

```bash
npm i playwright-core        # once
node render.js out/          # renders every template to out/*.png
```

Uses the system Chromium at `/opt/pw-browsers/chromium` (edit `render.js` for a local
`npx playwright install chromium` path instead).

## Making variants

- **Per-niche** (ad03): change "plumber" and the background image — generate a new
  text-free background scene and drop it in `assets/`.
- **Per-ZIP**: add the ZIP code to any headline, e.g. "Only ONE plumber gets 33101."
- **Scarcity counts** (ad04): only add "X spots left" claims when a real card is filling —
  keep ads truthful.

## Assets

- `assets/logo-mark.png` — the real ZipPilot mark (from the site favicon, 500px). Replace
  with a higher-res export when available; the wordmark is live text (Poppins 800).
- `assets/qr-thezippilot.png` — a real QR code that resolves to TheZipPilot.com. Regenerate
  per campaign with any QR tool if you want per-ad tracking URLs.
- `assets/bg_*.png` — AI-generated background scenes (fal.ai nano-banana-2, 2K), generated
  with strict no-text prompts. They contain no product imagery — the mailer card itself is
  deliberately never depicted, because the real card design doesn't exist yet.
- `assets/poppins-*.woff2` — Poppins 500/600/700/800 subsets.

## Design system (base.css) — v3, mood-board structure

Structure follows the approved mood board: white logo chip top-left, color-mixed
Poppins-800 headlines, glossy 3D hero objects (assets/hero_*.png, generated text-free
in brand palette), circular feature-icon rows, pill CTA. Light (white) and brand (navy)
background modes alternate across the set via body.light.

### Original tokens

Navy `#0A1E3C` · blue `#2F80ED` · green `#5BC236` · ice `#9DC3F5`. Locked header (logo +
wordmark), locked footer (green pill CTA + TheZipPilot.com). Ads vary only the middle
content. When the real card design is finalized, add a photographed/composited card ad —
never an AI-invented one.

## Personality series (ads 11-16)

Funny, niche-specific poster ads so a small-business owner instantly sees themselves:
tortoise mechanic, lion in the barber chair, sloth landscaper, octopus plumber, hungry
bulldog at an empty table, rocket tortoise (generic slow-growth). Hero photos are
AI-generated (nano-banana-2, text-free, subject on the right half); headline, chip,
copy and CTA are live template text. To make more niches, generate a new right-weighted
comedic hero, then copy any ad1x file and swap headline/sub/CTA.

## Poster series (ads 21-30) — clean flat-color mood-board style

Ten unique layouts, no shared chrome beyond the plain logo (mark + wordmark, no card/chip)
and a small site line. Each ad is its own color world with the animal ON the flat field and
text set into the scene's negative space — no panels, no scrims: sloth wagon (purple),
mail-satchel snail (maroon), rocket retriever (sky), goldfish-shark (navy), tortoise-vs-
cheetah split (white), giraffe (white), skateboard turtle (green), lion-mane kitten
(charcoal), mail-carrier retriever holding a blank card (cream — the physical-card
explainer), carrier pigeon (teal). Scene images are generated on exact-hex flat backgrounds
so live text sits directly on them. The card the retriever holds is deliberately blank.

## Card & opt-in series (ads 31-34) + the card itself

`card_front.html` is the actual mailer card as an HTML template, matching the original
sample design (navy brand panel, 8 front tiles with the sample businesses, real QR).
Rendered at 2x to `assets/card_front.png` via scratch render_card.js (viewport 1600x860,
deviceScaleFactor 2). Because we author the card, showing it in ads is now honest —
update the template as the real card evolves and re-render.

- ad31 card reveal — "Meet the card." product-shot layout with feature pills
- ad32 opt-in loop — "Land. Scan. Save." 3-step: card lands → QR scan → promo redeemed
- ad33 fridge — the card magneted on a fridge: "The card they keep."
- ad34 scan/save/win — phone mockup of the offer page UI (sample offers, labeled as samples)

## Consumer series (ads 41-44) — cinematic doorstep scenes

Homeowner-facing ads for mailed ZIPs: the card as a doorstep moment. Full-scene cinematic
photography (no flat backgrounds), comedy as the focal point, plain logo + site line small
at an edge. Peephole cat ("Ding dong. It's the good kind of mail."), porch grandpa
("Old habits don't die"), caped grandma mailbox sprint ("Race you to the mailbox."),
doorstep sloth hug ("Some mail deserves the fridge."). Cards in-scene are plain navy,
deliberately blank.

## Gag-scene consumer series (ads 51-60)

Ten scenes where the humor lives in the image itself and text stays small, in reserved
dead space, never over the subject. No em dashes in copy. Masked squirrel mailbox heist,
five-dog card queue, card in a gilded frame, cat guarding the card, flamingos staring at
the mailbox, toddler-vs-retriever tug of war, peephole crowd (carrier + cat + raccoon +
pigeon), pool-float grandpa, raccoon night fridge raid, and the pet parade. Carrier
uniforms were edit-passed to plain navy (no USPS-style insignia). Cards in scene stay
plain navy.

## Fold-concept pair (ads 61-62, portrait 1080x1350)

Surreal single-metaphor posters in the folded-map style: a plain-uniform carrier folding a
grayscale neighborhood map toward a homeowner's door ("Your ZIP code? Folded.") and a
golden retriever dragging the map fold to a navy mailbox ("The neighborhood? Delivered.").
Off-white studio world, green pins as the only color pop, logo top right, headline
top left in navy plus green. Scenes are text-free with a clean upper third.

## Busted (ad 63, portrait 1080x1350)

Wien Energie homage: a poodle caught paws-up in a motion-sensor spotlight at night, the
actual printed card (card_front design) composited at its feet at true postcard size via nano-banana-2/edit, open mailbox behind. "Caught red-pawed. 16 local deals on
one card. People get protective." Tiny copy bottom left in the dark zone, logo bottom right.

## Full card + mailbox product mockup (card_full.html, mockup_mailbox.html) — v2 design-focused

card_full.html is the complete 12x10 landscape mailer (8 full slots + central banner),
built to the media-kit spec: top/bottom rows of four 3"x4" ads, 12"x2" ZipPilot banner
with the single real QR. Each ad is independently designed around the REAL logo files
pulled from the production site (/logos/*), with offers taken from the site's own
offers dataset (Buckeye $79 drain cleaning, Neighborly Loaf free coffee, Estrella 20%
off, Pinto's $89 driveway wash, GRC free home-value report, Javi's free policy review).
Innovat3's offer follows the user's supplied reference; Avenix AI's audit offer is a
placeholder to verify. mockup_mailbox.html composites the card render over the AI
mailbox scene (text-free) and adds the slot-size legend strip (half/full/double)
outside the photo, per the spec. Render via scratch render_cardfull.js + render_mock.js
(1800x1500@2x and 3000x2000).

### v2 lineup (design-focused)

Top: Estrella Medical ($59/mo community plan, photo-top), Best Vision Eye Care (50% off
exam, teal clinical), Ruiz Legal (gold-framed ivory serif, real logo, free 30-min
consultation per site data), Best Vision Accounting ($99 tax prep, navy fintech).
Bottom: GRC Lending ($1,000 closing credit, full-bleed home photo), In Handsome Barbell
($0 enrollment, dark iron full-bleed), Innovat3 (20% growth pack, green tech), Javi's
(free policy review, classic white). Banner: route-motif SVG, value chips, bracketed QR.
Best Vision (both) and In Handsome Barbell have no logo files on the site - their lockups
are crisp typographic placeholders built to be swapped for real logo files. Phones for
those three are 555 placeholders; all other contact data comes from the site dataset.

## In-mailbox scene (mockup_mailbox_in.html)

Full-bleed 3:2 scene with the card sitting in the open mailbox: background photo, card
render, then clipped foreground copies of the same photo (mailbox mouth band + open
door polygons) layered back on top so the card tucks behind the rim with envelopes in
front. No placement legend. Tune .cardwrap left/top/width/rotation and the two
clip-path polygons to reposition.

## Fridge scene (mockup_fridge.html)

Premium kitchen scene: the full card magneted flat on an integrated stainless fridge
door (text-free generated scene), two CSS brand-color magnets, soft shadow, and a warm
light-sweep overlay matching the scene's window light. Card fully visible, no occlusion.

## Counter flat-lay scene (mockup_counter.html)

Top-down marble-counter scene with the card at TRUE physical scale: the cappuccino
saucer (~6in) anchors the card at 12in wide (~115px/in in this frame). Card fully
visible, slight rotation, soft flat shadow; monstera leaf, coffee and house keys
provide size reference and lifestyle warmth.

## Scene set 2 (mockup_doormat / mockup_corkboard / mockup_nighttable)

Three more true-scale scenes of the final card, each a different story, angle and mood:
doormat delivery (top-down, morning sun, 30in coir mat and sneakers as scale anchors;
sneaker branding edit-passed away), entryway corkboard (frontal, pinned with a CSS
pushpin among blank 3in sticky notes), and evening coffee table (lamp glow, tea and
reading glasses, warm light overlay on the card). Card fully visible in all three.
