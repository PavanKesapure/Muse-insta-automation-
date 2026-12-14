# 1M+ Reel Reach — Growth Plan (dono accounts)

Goal (Pavan, 2026-12-14): @aionpaper.daily (EN) aur @kagazparai (HI)
dono par 1M+ reel reach. "Kese lane hai tum dekho" — Muse owns how.
No bought followers, no bait, no scrapers, no copied content.

**Definition (honest):** Target = ek single reel par 1M+ *Viewers*
(unique accounts, estimated) per account. Views (plays, loops samet)
alag metric hai aur hamesha zyada dikhta hai — dono track honge, lekin
goal Viewers par count hoga, Views par nahi. Account-level 30-day
Viewers bhi dashboard mein rahega.

## Baseline — 2026-12-14 ~15:00 IST (instagram-cli insights)

Accounts 2026-12-13 ko bane; dono Creator, 4-4 posts, **2-2 followers**.

| Metric | @aionpaper.daily (EN) | @kagazparai (HI) |
|---|---|---|
| Followers | 2 | 2 |
| Account Views (30d window, Dec 13 tak) | 44 | 164 |
| Account Viewers est. (30d) | 20 | 217 |
| Reel 1: Gemini Transcribe (13 Dec eve) | 43 views, 2 likes, 5 shares | 125 views, 3 likes, 0 shares |
| Reel 2: GPT-6.3 Astra (14 Dec morning, ~8h purani) | 201 views, ~4 viewers est., 5 likes, 0 shares/saves | 788 views, ~114 viewers est., 8 likes, 1 save, 0 shares |
| Avg watch (Astra) | 24s / 40s (tiny sample) | 10s / 36s |
| Skip rate first-3s (Astra) | 0% (tiny sample) | 1.7% (tiny sample) |
| Carousels (13 Dec) | 11 views, 0 saves/shares | 7 views, 0 saves/shares |
| Profile visits (30d) | 9 | 12 |
| Comments total | 0 | 0 |

Caveats jo hamesha yaad rakho:
- Views >> Viewers (loops/replays/own checks). EN Astra 201 views par
  sirf ~4 viewers est. — views ko reach mat samjho.
- Sample itna chhota hai ki skip-rate/avg-watch abhi signal nahi,
  noise hai. Pehli reels par ~44-54% log 3s mein gaye the (13 Dec
  check) — hook rule usi se aaya.
- Positive signal: HI Astra reel ne ~114 unique viewers tak
  non-follower distribution paya (2 followers wale account par) —
  matlab system test-pool se bahar nikal raha hai. EN abhi peeche hai.
- Shares/saves lagbhag zero — yahi sabse bada gap hai (neeche dekho).

## Research — 1M reach asal mein kese aata hai (2026)

### Algorithm ke top signals (Instagram khud bolta hai)
- Mosseri (Jan 2025, phir Oct 2026): top 3 signals = **watch time,
  likes per reach, sends (shares) per reach**. Sends non-followers ke
  liye thoda zyada matter karte hain, likes followers ke liye.
  [whattoupload](https://www.whattoupload.com/blog/how-the-instagram-algorithm-works)
  [handlepilot](https://handlepilot.com/blog/instagram-algorithm)
- Meta Reels system card (Nov 2025): ranking predict karta hai —
  3s se kam watch, 95% viewers se zyada watch, share, comment,
  follow, audio use. Matlab **pehle 3 second aur ending dono** count.
- Distribution ladder: reel pehle chhote test audience ko, perform
  kare to badi audience, phir aur badi. Small creators ko bhi
  non-follower test milta hai (Mosseri Sep 2026: originality, recency,
  small-creator testing). Follower count gate nahi hai — rates gate hain.
  [whattoupload trial/originality](https://www.whattoupload.com/blog/why-are-my-reels-getting-no-views)
- Originality: copied/reposted content recommendations se bahar;
  watermark wali reels kam recommend hoti hain. Hamara content 100%
  original code-drawn hai — ye advantage hai, banaye rakho.
- Trial Reels non-followers-only test ke liye hain, lekin professional
  account ko **200 followers** chahiye — abhi available nahi. 200
  followers cross hote hi hook-testing ke liye unlock hoga.
  [virlo](https://virlo.ai/blog/use-instagram-trial-reels-without-hurting-your-reach)

### Benchmarks (estimates — Instagram official norms publish nahi karta)
Third-party studies ke ranges, direction ke liye, guarantee nahi:
- 3s retention: <50% weak, 55-65% average, >70-75% outlier signal.
  Skip rate >40% = hook problem. [sled-inst](https://sled-inst.pro/en/articles/instagram-reels-retention)
  [creatorinsights](https://creatorinsights.in/blog/how-to-break-out-of-200-view-jail-on-instagram-reels)
- Avg watch / duration (30-60s reel): >40% working, >55% strong.
  Tech-education niche mein ~55% avg watch top-tier mana jata hai
  (Buffer study via [viralefy](https://blog.viralefy.com/en/reels-3-second-hook-structure-doubles-watch-time) — estimate).
- Sends per reach: ek creator ke 5 reels jo 1M+ gaye, unka median
  **2.1% sends/reach** tha vs purane format ka 0.4%; likes/reach 5.9%
  vs 1.7%; avg watch 31.3s vs 5.6s. Ek account ka data hai, lekin
  direction clear hai: 1M wali reels share hoti hain.
  [getkeyframes](https://getkeyframes.com/blogs/guides/instagram-algorithm-2026)
- Save rate: 2-4% of views average-good, >6% high reference value
  (listicle/cheat-sheet formats). [creatorinsights](https://creatorinsights.in/blog/how-to-analyze-competitor-instagram-reels-engagement-rate)
- Captions on-screen retention badhate hain (muted viewing default hai).

### Timing / cadence
- India reels: evening 6-9/7-10 PM IST sabse strong window, morning
  7-9 AM secondary. Studies disagree on exact hour, agree evening +
  midweek. [marketingmonster](https://marketingmonster.in/best-time-to-post-on-instagram-in-india/)
  [webhippo](https://webhippo.in/blog/best-time-to-post-on-instagram)
- Hamare slots (7 AM + 7 PM IST publish) already in windows mein hain.
  EN global audience ke liye 7 PM IST = US morning / EU afternoon —
  acceptable; EN ka asli test data aane par slot tweak sochenge,
  abhi schedule locked hai, mat chhedo.
- Cadence: 2 reels + 1 carousel /day/account = hafte mein 14 reels
  shots per account. Volume hi outlier probability hai — lekin sirf
  tab jab har reel score gate pass kare. Quality gate > volume.

### Audio
- Hum voice + SFX use karte hain, trending audio nahi. Assessment:
  trending audio discovery surface (audio page) deta hai, lekin
  voice-explainer format mein music bed retention ko hurt kar sakta
  hai aur copyright/claim risk hai. Reference creators (itsflxkzy,
  techstackbro) bhi voice-first, no music bed — unki badi reels
  isi se chali. **Decision: voice+SFX hi rakho.** Optional test
  (Phase 2): ek reel/week original audio ke neeche bahut halka
  library-music bed, A/B sirf tab jab baseline stable ho.

### Cross-posting (YouTube Shorts / X / Facebook)
- Apna clean master har platform par post karna allowed hai; penalty
  watermark/repost par hai, cross-post par nahi.
  [feedrick](https://feedrick.com/blog/cross-posting-short-videos)
  [postmesh](https://postmesh.app/blog/does-cross-posting-hurt-engagement)
- Fayda: Shorts search-driven hai (evergreen), X par GitHub-repo
  content naturally chalta hai, FB crosspost se extra views.
  Cost: har platform ka caption/title alag, upload time.
- **Decision: Phase 1 mein sirf Instagram focus.** Phase 2 (10K+
  reach ke baad) Shorts + X cross-post shuru, clean master se,
  platform-native caption ke saath. Abhi scatter mat karo.

### Niche format learnings (apne reference study se)
- itsflxkzy/adilet: dense metaphor machine, hook payoff <1.5s,
  visual change ~0.6s, keyword-CTA funnel (hum genuine comment CTA karenge, fake bait nahi —
  uski jagah share-trigger ending, neeche).
- techstackbro: desi pain topics, proof screen + score stamp,
  honesty beat, recap card, double CTA. Median likes kam, lekin
  sahi topic (Vastu) par 596 likes/1339 comments — topic selection
  hi outlier banata hai.
- GitHub-repo reels: FREE + number + result hook, verified stars,
  honesty catch — save/share dono trigger. Evening slot already ye hai.
- Carousel creators: save-worthy listicles; hamara v3 art-first
  carousel isi liye hai.

## Followers goal — minimum 1,000+ naye followers/week/account
(Pavan, 2026-12-14 15:02 IST: "goal mein min 1k plus follows a week")

### Ramp honesty — math pehle
Abhi 2-2 followers hain. 1,000/week ka matlab hai ~143 naye
followers roz/account. Followers reach se aate hain, hawa se nahi:
- Follow rate benchmark (estimate): achhi reel par follows/viewers
  ~0.3-1%; profile visits → follows ~10-25% jab profile funnel
  strong ho. Profile visits aam taur par viewers ka 1-3% hote hain.
- Math: 1,000 follows/week ke liye chahiye ya to
  (a) ~100K-330K weekly unique viewers (0.3-1% follow rate par), ya
  (b) ~4,000-10,000 profile visits/week (10-25% conversion par).
  Dono hi matlab: pehle reach, phir 1K/week. Ulta nahi hoga.
- Isliye phased weekly targets (per account, naye followers/week):
  - Week 1-2 (14-28 Dec): build phase — target 50-200/week.
    Profile funnel complete, series identity, pehle 200 followers
    (Trial Reels unlock) sabse bada milestone.
  - Week 3-6: 200-500/week, jab median reel viewers 1K+ aur ek
    10K+ reel aa jaye (Phase 1 exit).
  - Week 7-12: 500-1,000/week, Phase 2 levers (trial A/B,
    cross-post, collab) ke saath.
  - 1,000+/week sustained: tab jab weekly viewers ~100K+ stable ho
    (aam taur par Phase 2 ke beech/Phase 3 ki shuruaat). Ek viral
    reel isse pehle bhi ek hafte mein 1K+ de sakti hai — woh bonus
    hai, baseline nahi.
- Target phir bhi 1,000+/week hi rakha hai as the bar; dashboard
  har Sunday actual vs phased target dikhayega, gap ki wajah
  (reach kam ya conversion kam) alag-alag bataega. Bought followers/
  follow-bait se number pura karna banned hai — woh reach ko
  maar deta hai aur goal ke khilaf hai.

### Follow-conversion system (reach ko followers mein badalna)
1. **Profile funnel:** bio promise clear hai (roz 2 reels, 40s,
   free tools/repos, timing). Pinned 3: (i) intro/"start here"
   reel — kaun ho, roz kya milega; (ii) best-performing reel;
   (iii) best save-worthy carousel. Highlights 5 (Start Here,
   Free Tools, GitHub, AI News/Khabar, Prompts) logo-palette
   covers ke saath. Profile visit → follow conversion yahi se
   badhta hai. Pin/highlight app se manual — checklist Pavan ko,
   covers hum banakar denge.
2. **Series/part-2 follow trigger:** har series reel par number
   ("Free Repo #12", "Myth vs Sach #3") + end mein agle part ka
   specific vaada ("kal ek aur free repo jo X karega") — follow
   karne ki concrete wajah, bait nahi. Winner reel (3x median)
   ka part 2 7-10 din mein, part 1 ko pin/comment mein reference.
3. **End-card follow reason (har reel):** share-trigger ke saath
   ek line follow reason, value-based: "roz 2 free AI tools,
   40 second mein — follow kar lo, kal phir milega" type. Script
   score CTA criterion mein check: share-trigger + loop +
   follow-reason teeno, bina "follow karo warna..." bait ke.
   Caption ki pehli 2 lines mein bhi series + follow reason.
4. **Comment replies:** har comment ka reply 24h ke andar
   (value-add, sawal ka jawab). Achha sawal = comment-reply reel
   (Phase 2 se weekly, pehle jab comments aayein). Apna first
   comment har reel par: extra tip + series ka agla topic teaser.
4b. **DM follow-first (user 2026-12-14):** har DM reply ki pehli
   line polite follow ask (value: roz 2 reels 7 AM/7 PM, miss na ho),
   phir sawal ka pura jawab usi message mein — gatekeeping nahi.
   EN: "First, hit follow so you don't miss our 2 daily AI reels
   (7 AM & 7 PM IST) ✂️ Now your question — ..."
   HI: "Pehle follow kar lo, roz subah 7 aur shaam 7 baje AI reels
   aati hain, miss ho jayengi warna 🙏 Ab tumhare sawal par — ..."
   Requests accept+reply; sensitive/collab DM user ko pehle batao;
   spam/scam par reply nahi.
5. **Story follow prompts:** roz 1 story — topic poll, kal ki reel
   ka teaser, ya best reel reshare with "roz ke liye follow"
   sticker. Halka rakho; reel production disturb na ho.
6. **Sister-account cross:** bio links already; hafte mein 1 story
   dusre account ki best reel ki (EN↔HI audience alag hai, isliye
   sirf story, feed spam nahi).

### Follow metrics (Sunday dashboard mein mandatory)
Per account, week-over-week:
- Naye followers is hafte (target vs phased target vs 1,000 bar).
- Follows from reels (insights), follows/viewers % per reel
  (median + best reel).
- Profile visits, profile visits → follows conversion %.
- Diagnosis rule: viewers badhe lekin follows/viewers <0.3% →
  conversion problem (profile funnel/end-card fix). Conversion
  theek (>0.5%) lekin viewers kam → reach problem (hook/topic/
  sends fix). Dono ka ilaaj alag hai, dashboard alag bataega.

## Strategy — ek line mein
**Volume × quality × shareability.** 1M reach outlier-driven hai;
koi formula guarantee nahi deta. Plan har reel ko outlier ke layak
banata hai (hook, retention, send-trigger) aur shots ki sankhya
max rakhta hai (14/week/account), taaki probability compound ho.
Har hafte data se seekho, winner ko remake/series banao, loser
format ko kill karo.

## Phases

### Phase 1: 0 → 10K reach (abhi se; ~4-8 hafte estimate)
Goal: har reel reliably test-pool se bahar nikle; pehle 200-1000
followers; Trial Reels unlock (200 followers).
Already in system: hook rule (payoff 2s + interrupt 3s), script
score gate >=80, 8 pillars rotation, GitHub trending evenings,
alag topic/design per account, profile SEO (name keywords, bio,
sister links — apply ho raha hai), daily improvement loop,
self-recheck auto-publish, animated carousel covers (v3).
NEW levers add karo:
1. **Share-trigger ending (har reel):** last beat mein specific
   person ko bhejne ki wajah — "ye us dost ko bhejo jo abhi bhi
   paid PDF tool use karta hai" type, bina bait ke. Sends/reach
   hi non-follower growth hai; abhi shares ~0 hain.
2. **Loop ending:** last line hook se jude, taaki replay natural ho
   (watch time + views). Script scoring mein CTA criterion ke andar
   loop/share-trigger check add.
3. **Series formats (2 fixed):** EN "Free Repo of the Day" evening
   already hai; HI "Roz ka Free Tool" + hafte mein 1 "Myth vs Sach".
   Series = follow karne ki wajah + profile par binge.
4. **Pinned funnel:** 3 pinned posts (best carousel, best reel,
   intro/"start here") — profile visit → follow conversion.
   Pin app se manual hai; checklist Pavan ko.
5. **First comment (apna):** publish ke turant baad ek value-add
   comment (extra tip/link context + keyword delivery), fake bait nahi. Comment-reply
   reels tab jab comments aane lagein.
6. **Story polls:** din mein 1 story (poll/question) agle topic par —
   audience signal + profile activity. Halka rakho, reel slot
   disturb na ho.
7. **Winner remake rule:** koi reel median se 3x views kare to
   7-10 din mein usi format/topic-angle ka part 2 ya remake
   (naya hook), 30-day dedupe ka exception sirf format ke liye,
   topic fresh.
Exit criteria: median reel viewers >1,000, koi ek reel >10K viewers,
followers >200 (trial reels unlock), sends/reach median >0.5%.

### Phase 2: 10K → 100K reach (~2-4 mahine estimate, Phase 1 ke baad)
- Trial Reels se hook A/B testing (ek topic, do hook variants).
- Cross-post: YouTube Shorts (dono language channels/series) + X
  (repo reels), clean master, native captions.
- Collab posts: chhote AI/tech creators ke saath collab (dono
  profiles par ek post) — audience borrow, bina paid promo.
- Remix/duet sirf tab jab original value add ho (originality rule).
- Comment-reply reels weekly; audience ke sawal = ready topics.
- Timing test: EN evening slot 7 PM vs 9 PM IST ek-ek hafta A/B
  (schedule change Pavan approval se).
- Music-bed A/B ek reel/week (upar audio decision dekho).
Exit: median viewers >10K, ek reel >100K, followers >5K,
sends/reach median >1%, saves/reach >1% listicles par.

### Phase 3: 100K → 1M reach (outlier hunting)
- Jo format 100K gaya, uski series ko daily flagship banao;
  baaki slots experiments.
- Trend-jacking speed: breaking AI news par same-slot reel
  (research-to-publish <2h already hai — ye hamara edge hai).
- Bade creators ke saath collab, podcast/community appearances,
  GitHub repo owners ko tag/credit (unka repost = distribution).
- Har 100K+ reel ka post-mortem: hook, topic, sends — pattern
  reference_patterns.md mein; agle 5 reels usi pattern par.
- Paid boost: sirf tab jab organic winner prove ho chuka ho aur
  Pavan approve kare — goal organic hai, boost default nahi.
Exit: ek reel 1M+ viewers per account. Phir goal repeatability
par shift: har mahine ek 1M+ shot.

## Weekly dashboard + decision rules
Har Sunday weekly summary (existing loop) mein ye table dono
accounts ke liye, pichle hafte se compare:
- Reels published, median viewers, max viewers, median avg-watch %,
  median skip rate, sends/reach, saves/reach, likes/reach,
  follows from reels, profile visits, follower total.
- Followers block (1K/week goal): naye followers is hafte vs
  phased target vs 1,000 bar, follows/viewers % (median + best),
  profile visits → follows conversion %, diagnosis (reach problem
  ya conversion problem — upar wale rule se).
- Data: reels_performance_log.jsonl + carousel log; metrics
  insights-media se, age note ke saath. Jo metric na mile, "n/a".
Decision rules:
- **Double-down:** format/pillar median se 2x viewers ya sends/reach
  >1.5% → agle hafte us pillar ke slots badhao (rotation ke andar).
- **Kill/pause:** pillar 4 reels tak median ke 50% se neeche aur
  sends ~0 → 2 hafte pause, wajah log karo.
- **Hook fix:** skip rate >40% do reels lagatar → hook formula
  badlo (reference_patterns se naya), topic nahi.
- **Retention fix:** avg-watch <35% of duration → script chhota
  (30-35s) ya mid-reel open loop add.
- **Share fix:** views theek lekin sends/reach <0.3% → ending
  share-trigger aur topic ka "kisko bhejun" angle revise.
- Ek hafte mein ek bada variable badlo (daily loop ka one-improvement
  rule bana rahega); Sunday ko decide, Monday se apply.

## Pehle 7 din (15-21 Dec 2026)
1. Aaj shaam (14 Dec): context-mode (EN) + libredesk (HI) reels —
   share-trigger ending ke saath (run ko note gaya hai via plan).
2. Profile SEO + logo apply verify; pinned posts checklist Pavan ko;
   highlights covers logo palette mein.
3. Har reel script score ke saath share-trigger + loop ending check.
4. Story poll roz 1 (topic vote) — halka, manual/connector se.
5. Carousel v3 daily system mein (15 Dec se already planned).
6. 20 Dec (Sunday): pehla weekly dashboard is format mein +
   pehla kill/double-down decision.
7. Koi schedule/style/voice change nahi is hafte — sirf endings
   aur measurement. Baseline saaf milega.

## Honest timeline
- 10K reach wali pehli reel: 2-6 hafte realistic agar hook/share
  fixes kaam karein; guarantee nahi.
- 100K: 2-5 mahine. 1M: outlier event hai — 3-12 mahine ka
  planning horizon rakho; kabhi pehle bhi ho sakta hai (ek sahi
  topic + sends spike), kabhi zyada bhi lag sakta hai.
- HI account EN se aage nikal raha hai (desi audience + Hinglish
  scarcity). EN global competition zyada hai; wahan GitHub-repo
  aur free-tool angle sabse strong shot hai.
- Jo cheez timeline kharab karegi: inconsistent posting, score
  gate bypass, bait/shortcut (recommendation eligibility khatm),
  har hafte format badalna bina data ke.

## Wiring (kya kahan laga)
- Ye plan: goal workspace files/GROWTH_PLAN_1M.md.
- CHANNEL_PLAN.md mein "1M reach goal" section add — har run
  (morning/evening/carousel) use padhta hai, isliye share-trigger/
  loop-ending/dashboard rules wahi se apply honge. Cron schedule
  ya timing touch nahi ki (aaj ka 5PM run disturb nahi hoga).
- Sunday weekly summary already teeno crons mein hai; dashboard
  format upar wala use hoga (CHANNEL_PLAN section se).
- Repo sync: plan ka summary Muse-insta-automation repo mein
  agle regular repo-sync ke saath jayega (secret-free hai); alag
  se push abhi nahi kiya taaki parallel runs se conflict na ho.

## Comment CTA rule
COMMENT CTA (user rule 2026-12-14 18:52 IST, applies from 2026-12-15 morning run; do not disturb 2026-12-14 evening run): every reel ends with a comment CTA — end-card visual + spoken line. Two allowed forms, pick per topic: (A) genuine question viewers can actually answer (EN: 'Tell me in the comments — would you use this?' HI: 'Comment mein batao — tum ye use karoge?'); (B) useful keyword tied to real value (e.g. 'Comment REPO' / 'Comment mein REPO likho') ONLY when we actually deliver: repo/tool link in caption + own first comment, and keyword comments get a reply with the link (DM follow-first rule still applies if they DM). No fake promises, no bait-and-switch, no 'comment X for part 2', keyword must match the promised resource. Caption repeats the same comment CTA. Script CTA score (/10) now requires: share-trigger + loop + follow-reason + comment CTA; missing comment CTA caps CTA at 5/10.
