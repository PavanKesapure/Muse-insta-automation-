# Instagram Profile SEO — Proposal (Pavan approval pending)
Date: 2026-12-14 IST · Status: NOTHING applied live yet. Logos + bios pehle Pavan approve karega, phir apply honge.

## Logos (ready, approval pending)
- English @aionpaper.daily: `logo_aionpaper_daily_1024.png` — Paper Robot head, deep purple/cobalt layered papercut, yellow bulb antenna, coral cheeks. Global/premium feel.
- Hinglish @kagazparai: `logo_kagazparai_1024.png` — same Paper Robot family, teal-mint background, marigold orange/yellow paper sunburst. Warm desi feel.
- Dono ek nazar mein alag (purple vs teal/marigold), phir bhi ek hi family. Koi text nahi, bada face — 40px circle par bhi robot saaf dikhta hai (`logo_preview_circle.png`).
- Apply command (approval ke baad): `instagram-cli set-profile-picture` har account par apni file.

## Current profile audit (2026-12-14, instagram-cli profile read)
| Cheez | @aionpaper.daily (EN) | @kagazparai (HI) |
|---|---|---|
| Name field | "AI on Paper" (brand only, koi search keyword nahi) | "Kagaz Par AI" (brand only, koi search keyword nahi) |
| Bio | "AI & tech, explained on paper ✂️ 2 reels daily, 40 seconds each. 7 AM • 7 PM" | "Roz 2 AI tech reels, Hinglish mein ✂️ Kagaz par samjhaya, 40 second mein. Subah 7 • Shaam 7" |
| Bio links | koi nahi | koi nahi |
| Account type | Creator, public | Creator, public |
| Posts / followers | 4 posts, 2 followers | 4 posts, 2 followers |
| Category / highlights | API mein expose nahi hota — app mein check karna hoga | API mein expose nahi hota — app mein check karna hoga |

Problems: (1) Name field Instagram search ka sabse bada keyword slot hai — abhi sirf brand hai, "AI tools" / "AI Hindi" jaisa search shabd nahi. (2) Bio mein value hai lekin search keywords (free AI tools, GitHub) aur CTA (follow/save) nahi. (3) Koi link nahi. (4) Highlights/pinned ka koi system nahi — naya visitor 3 second mein samajh nahi pata channel kya hai.

## Proposed — English @aionpaper.daily (global keywords)
**Name field (29 chars):**
```
AI on Paper | AI Tools & News
```
Kyun: "AI tools" aur "AI news" woh shabd hain jo log search karte hain; brand pehle rehta hai.

**Bio (139/150 chars, ready to paste):**
```
✂️ AI tools, news & free GitHub finds
📄 Explained on paper in 40 seconds
🕖 New reels daily · 7 AM & 7 PM IST
👇 Follow & save to learn daily
```
Line 1 = keywords + value, line 2 = format differentiator (paper), line 3 = schedule, line 4 = CTA.

## Proposed — Hinglish @kagazparai (desi keywords)
**Name field (28 chars):**
```
Kagaz Par AI | AI Hindi Mein
```
Kyun: "AI Hindi mein" desi search phrase hai; Hinglish audience aise hi dhundhti hai.

**Bio (143/150 chars, ready to paste):**
```
✂️ AI Hindi mein, asaan Hinglish mein
🆓 Free AI tools + GitHub repos, roz
🕖 Subah 7 • Shaam 7 · sirf 40 second
👇 Follow + save karo, roz seekho
```

## Baaki SEO settings (dono accounts)
- **Username:** dono waise hi rakho — @aionpaper.daily aur @kagazparai chhote, brandable, keyword ("AI", "kagaz") already hai. Badalne ki zaroorat nahi.
- **Category:** Creator category "Education" rakho (agar app mein "Science & Technology" mile to woh aur behtar). Category label profile par dikhana optional — naam+bio zyada important hai. App mein manually set hoga, CLI se nahi hota.
- **Link strategy:** Abhi website/newsletter nahi hai, to ek link sister account ka do (EN bio link → instagram.com/kagazparai "Hindi version", HI bio link → instagram.com/aionpaper.daily "English version") — dono accounts ek dusre ko audience dete hain. Baad mein jab link-in-bio page bane (free tools list), wahi ek link replace karega. Link title chhota rakho.
- **Highlights plan (5, cover = logo palette mein ek bada icon, chhota text nahi):**
  - EN: Start Here · Free Tools · GitHub · AI News · Prompts
  - HI: Yahan Se Shuru · Free Tools · GitHub · AI Khabar · Prompts
  - Har highlight mein sirf best/save-worthy stories/reels; cover colors EN purple, HI teal/marigold taaki profile ek nazar mein pehchana jaye. Highlights app se bante hain (CLI sirf title rename kar sakta hai).
- **Pinned posts plan (3 pins, app se manually — CLI pin nahi kar sakta):**
  1. Best save-worthy carousel (abhi: "5 free GitHub repos" wali) — naya visitor pehle value dekhe.
  2. Channel intro reel (jab bane: "40 second mein AI, kagaz par") — abhi ke liye best-performing reel.
  3. Dusra strong carousel ("5 prompt tricks") ya weekly best reel — har Sunday review mein refresh.
- **Caption keyword consistency:** reel-seo skill already har caption mein primary keyword pehli line mein rakhta hai; profile keywords (AI tools / free GitHub / AI Hindi mein) captions mein naturally repeat honge taaki search profile + posts ko ek topic samjhe. Hashtags 3-5 hi rakho, branded #AIonPaper / #KagazParAI har post mein.
- **Alt text:** har post par alt text mein keyword + visual description (seo_notes mein already banta hai) — post karte time native field mein daalna hai jahan supported ho.
- **Cross-promo:** Har account ki bio link + kabhi-kabhi story mein sister account mention; captions mein dusre account ka spam mention nahi.

## Approval chahiye Pavan se
1. Dono logo pasand hain? (purple EN / teal-marigold HI)
2. Name field + bio text upar wala apply karun?
3. Sister-account bio links lagaaun?
Approve hote hi: profile picture + bio + links CLI se apply, phir live verify karke report. Category/highlights/pins app-manual steps ki chhoti checklist dunga.

## Applied 2026-12-14 ~15:00 IST (Pavan chose first cartoon logos over pro A/B)
- Profile pictures: first logos applied both accounts (review_pending false), live verified.
- Bios: exact proposed text applied both, live verified.
- Bio links: sister account links added both ("Hindi version" / "English version"), live verified.
- NOT applied (no CLI command): name fields (still "AI on Paper" / "Kagaz Par AI"), category Education, highlights, pinned posts — manual app steps for Pavan.
