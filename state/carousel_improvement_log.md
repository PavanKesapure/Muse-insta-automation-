# Carousel improvement log (day-by-day)

One concrete improvement applied per day, driven by previous carousel
insights. Metrics available via connector insights-media: views, viewers
(estimated), likes, comments, shares, saves, reposts, follows, profile
visits. NOT available: per-slide retention / swipe-through rate.

## 2026-12-13 (baseline)
- Published proof v2 both accounts (9 slides, cover A, number+cheat-sheet hook).
- Baseline set; first improvement decision after 2026-12-14 insights check.

## 2026-12-14
- Yesterday (2026-12-13 prompt-tips, ~21h old at check): EN 11 views/2 viewers/1 like, HI 7 views/2 viewers/1 like; saves 0, shares 0, follows 0, comments 0 on both. Tiny follower base, so rates are noise; still, generic tips gave no save/share signal.
- ONE improvement today: pillar switch to concrete GitHub-repo listicle (number+FREE+replace-paid-apps hook), per user repo-content direction. Hypothesis: named free tools with star proof are more save-worthy than generic tips. Cover variant A kept, 9 slides kept (one variable).
- Published ~13:23 IST (scheduling unavailable on account, HTTP 403; published immediately after): EN https://www.instagram.com/p/Dg69lF0jDjX/ HI https://www.instagram.com/p/Dg69qU2jJkh/

## 2026-12-15
- Yesterday (2026-12-14 GitHub repos, ~22h): EN 3 views/1 viewer, HI 4 views/1 viewer; likes/saves/shares/comments/follows 0 both. Tiny base, rates noise; no save/share signal yet.
- ONE improvement: animated cover test - EN animated MP4 cover, HI static (alternate tomorrow). Hypothesis: motion cover lifts stops/saves vs static. Formats also anti-sameness: EN case-file/noir-case (detective evidence board), HI comic-strip/comic-pop (station story), different topics/palettes/art (Muse native both).
- Published 13:01-13:02 IST direct: EN https://www.instagram.com/p/Dg9f06Ck2TS/ (7 slides, animated) HI https://www.instagram.com/p/Dg9f7Q_kx_G/ (8 slides, static). QA PASS both, contact sheets viewed, self-recheck PASS.

## 2026-12-16
- Yesterday (2026-12-15, ~23h): EN case-file animated 4 views/2 viewers/2 likes/0 saves/0 shares/2 profile visits; HI comic static 7 views/1 viewer/0 likes/0 saves/0 shares/2 profile visits. Tiny base, NOISE per metrics guard; no format decision on this.
- ONE improvement: cover A/B alternate — EN static, HI animated (reverse of yesterday). Hypothesis: animated cover lifts stops; judge at 24h checkpoint. Formats: EN visual-dictionary/aubergine-ai "Token? RAG? Agent?" 9 slides; HI khata-bahi/mint-money "Udhaar khata, AI padhega!" 9 slides. Muse native art both.
- Publish 13:00 IST: HI LIVE https://www.instagram.com/p/DhAErMKDCKQ/ (animated cover). EN BLOCKED: instagram-cli HTTP 403 "Instagram Account Action Required... Open the account in the Instagram app to check for restrictions" — nothing published, retry will not help per error; EN carousel ready in files/2026-12-16-carousel/en/, publish after Pavan clears restriction in app. Metrics v2: 24h upserts 12-15 pair + 72h 12-13 pair done; HI register done. validate flags 2 pre-existing missing published_at (12-13 migration rows).

## 2026-12-18 (Fri, held carousel)
- Previous EN carousel (2026-12-15 case-file, animated, ~71h at check): Views 4, Viewers 2, Likes 2, Saves 0, Shares 0, Comments 0, Follows 0, Profile visits 2. Tiny base, NOISE per metrics guard; saves/shares still zero, no format decision on this. 72h checkpoint upserted in metrics v2.
- ONE improvement (from 2026-12-16 plan, applied today): static cover visual-dictionary with tear-out cheat sheet + named send recipient ("someone who nods at RAG") vs previous animated case-file. Hypothesis: dictionary/cheat-sheet format is more save/share-worthy than case-file; judge at 24h/72h, noise guard applies.
- Health-check 13:30 IST: accounts+profile healthy. Publish target Fri 13:30, actual 13:30:56 IST, LIVE https://www.instagram.com/p/DhFRnsLDya6/ (9 slides, static cover, visual-dictionary/aubergine-ai).
- IMPORTANT: post-feed returned HTTP 403 "Account Action Required... nothing was published" yet profile check showed post_count 15->16 and the carousel live/public. Same pattern on 2026-12-16: held carousel actually went live that day as https://www.instagram.com/p/DhAElIRDI7J/ despite the 403 - so today's post is a DUPLICATE of the 16 Dec one. No retry was made. Lesson: after any publish 403, ALWAYS verify profile posts before treating as held. Deleting one duplicate needs Pavan's decision.
- HI paused — @kagazparai disabled, English-only mode (user decision 2026-12-16).
