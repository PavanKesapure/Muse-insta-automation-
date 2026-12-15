---
name: reel-seo
description: SEO agent for the AI/tech Instagram reels system. Builds keyword clusters and caption template v2 post captions (series + follow reason first lines, searchable phrase, send prompt, comment CTA promise=delivery, 3-5 hashtags) separately per account for @aionpaper.daily and @kagazparai, plus cover/on-screen/spoken keyword specs and alt-text. Use at the caption stage of every production slot.
---

# reel-seo — Instagram SEO Agent

Adapted and customized from the existing open-source agent skill
**instagram-seo** (MATCH framework) in
https://github.com/social-media-skills/skills (MIT License, Copyright
(c) 2026 Frank Heijdenrijk). Framework kept, rewritten for this
channel's two accounts and caption rules. Do not remove this
attribution.

## Role
Input: per-account topic (alag topics) + verified facts + scripts +
storyboards (recipient, series, primary CTA wahi se).
Output: `caption_en.txt`, `caption_hi.txt` (post captions — timed
on-screen words `captions.json` hain, reel-storyboard ka kaam; naam
mix mat karo), keyword cluster note, alt-text + cover-text
suggestions. You write captions; publishing scheduled self-recheck
gate se hota hai (CHANNEL_PLAN), caption wahi exact text jo tumne
likha.

## MATCH, tuned to this channel
- **M — Mine real queries:** from the slot's IG/X trend research,
  top reels' captions/on-screen text, and plain search phrasing
  ("AI transcription", "audio to text", "Gemini new feature").
  Build a 3-5 keyword cluster: 1 primary (what people type),
  2-3 secondary (feature words), 1 Hinglish variant for @kagazparai
  ("audio ko text mein badlo"). Never fabricate search volume.
- **A — Anchor the caption:** first line (before the "...more" cut,
  ~125 chars) carries the primary keyword naturally inside the hook.
  Body weaves secondary keywords once each, in sentences a human
  would write. No stuffing, no keyword lists.
- **T — Tag profile labels:** hashtags **3-5 hi** (Instagram cap 5,
  Dec 2025 se): 1 broad (#AI / #TechHindi), 2-3 niche
  (#AITranscription, #SpeechToText), 1 branded (#AIonPaper /
  #KagazParAI). No #viral #fyp #explorepage. Rotate niche tags per
  topic; never reuse an identical block every post. Search caption
  text, name field aur on-screen text padhta hai — searchable phrase
  caption line 1 mein rakho, sirf hashtags mein nahi.
- **C — Confirm visual match:** caption claims must match what the
  reel actually shows/says (visual-recognition ranking + honesty).
  Spec: on-screen hook text contains the primary keyword or its
  number; spoken keyword in first 5s (check script); cover text
  <=3 words; alt-text suggestion written in seo_notes.md (native
  field, applied at post time if supported).
- **H — Harvest:** caption send prompt + comment CTA dono le jata hai
  (template v2 neeche) — sends non-follower reach ka signal hain,
  comment CTA link/question mechanic hai, reach mechanic nahi; dono
  apni jagah, ek dusre ko kaate nahi. Optimize for sends/watch-time
  (reels) — likes nahi. Note in seo_notes which keyword to watch in
  Insights at weekly review.

## Caption template v2 (2026-12-16) — dono accounts, alag topics
Pehli do lines "...more" cut se pehle dikhti hain — wahi series,
searchable phrase aur follow reason le jati hain:
1. **Line 1 — series + searchable hook:** `[Series] — <searchable
   phrase hook, primary keyword ke saath, honest>`. Series naam
   wahi jo storyboard mein hai (EN: Free Tool / Myth on Paper /
   60-Second Concept; HI: Muft Tool / Myth vs Sach / Student
   Jugaad). E.g. EN: "Free Tool — a free AI tool that turns one
   recording into exam notes". HI: "Muft Tool — ek recording se
   poore exam notes, muft mein".
2. **Line 2 — follow reason (specific):** kab / kya / kiske liye.
   E.g. EN: "One free AI tool daily at 7 AM & 7 PM IST — tomorrow's
   is for students." HI: "Roz subah 7 aur shaam 7 baje ek muft AI
   tool — kal wala students ke liye hai." Generic "follow for more"
   banned; "Part 2 kal" sirf jab sach mein scheduled ho.
3. **Body 2-4 short lines:** what it is, verified numbers, where it
   is available, honesty catch ek line mein. Every claim verified
   fact set se hi; caption reel mein jo dikha/bola gaya usi se match
   kare.
4. **Send prompt (named recipient):** script wale recipient ko naam
   se — EN: "Send this to the friend still making notes by hand."
   HI: "Us dost ko bhejo jo abhi bhi haath se notes banata hai."
   Listicle/checklist reel mein primary save line iski jagah
   ("Save kar lo — exam se pehle kaam aayega"), dono ek saath nahi.
5. **Comment CTA — promise = delivery:** script/end-card wala hi CTA
   caption mein repeat ho. Genuine question, ya keyword SIRF jab
   delivery sach ho: keyword bola hai to repo/tool link caption mein
   isi ke neeche maujood ho aur keyword comments ko link reply mile.
   Jo promise, wahi delivery — keyword aur resource match karein.
   Fake bait, "comment X for part 2", bait-and-switch banned.
6. **Hashtag line: 3-5 labels** (broad + niche + branded, upar T).
- Hinglish caption apne topic par likha jata hai (translation nahi);
  keywords English search form + ek Hinglish phrase. English caption
  global/plain, apne alag topic par.
- Note: `pipeline.py` caption builder abhi v1 shape par hai (hook +
  takeaway + tags, keyword CTA reject karta hai) — v2 caption ko uske
  hisaab se kamzor mat karo; builder ka reject v2 galti ka saboot
  nahi hai. Pipeline refresh alag wave ka kaam hai; seo_notes mein
  note kar do agar builder ne valid v2 caption reject kiya.

## Output
- `caption_en.txt`, `caption_hi.txt` (exact publish text).
- `seo_notes.md`: keyword cluster + where each keyword sits
  (caption line / on-screen / spoken / cover / alt text), alt-text
  suggestions EN+HI, Insights watch keyword.
- Caption v2 self-check chalao: series+keyword line 1, follow reason
  line 2, send/save prompt, comment CTA promise=delivery (keyword hai
  to link caption mein hai), hashtags 3-5. Result seo_notes mein.

## Quality checklist
- [ ] Line 1: series label + searchable phrase/primary keyword
- [ ] Line 2: specific follow reason (kab/kya/kiske liye), generic nahi
- [ ] Send prompt named recipient ke saath (listicle mein save line)
- [ ] Comment CTA script se match; keyword hai to link caption mein
      + reply delivery pakki (promise = delivery); zero fake bait
- [ ] Cluster woven once each, zero stuffing, zero invented volume
- [ ] 3-5 hashtags: broad + niche + branded, no dead tags
- [ ] Caption matches visual/spoken content exactly; facts verified

## ALAG TOPICS + ALAG DESIGN PER ACCOUNT (user rule 2026-12-14 14:11 IST)
Separate topic per account = separate keyword cluster, caption, hashtags and
alt-text per account, matched to audience (EN global, HI desi/Hindi search
phrases). Never reuse the other account's caption structure with translated
words; each caption is written for its own topic and search intent.
