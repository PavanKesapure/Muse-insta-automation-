# SFX subset — wyzowl/sfx-kit (CC0, VENDORED 2026-12-16)

Status 2026-12-16: **vendored** after user approval (07:08 IST).
27 WAV files flat in this folder (2,602,152 bytes total, 48 kHz/24-bit)
+ `LICENSE` (CC0 1.0 Universal), sparse-checkout only the manifest
paths from wyzowl/sfx-kit commit
92780e7ab0cdfb557497a988089c47f46e8c7412. `manifest.json` status is
`vendored` with per-file bytes/sha256/channels/duration.
Renderer-synthesised SFX remain the fallback if a file is missing.

## Licence verification (from repo text, read 2026-12-16)

- Repo: https://github.com/wyzowl/sfx-kit (320 sounds, 67 MB total,
  WAV 48 kHz 24-bit, version 1.0.0 per README).
- `LICENSE` in the repo root is the full **CC0 1.0 Universal** legal
  code. README licence section: "CC0 1.0 Universal: no rights
  reserved. Use the sounds and the data for anything, commercial or
  not, change them, and share them, with no need to ask or credit."
- Provenance: README states every sound is synthesised by code, no
  recordings/samples/other libraries — so no per-file third-party
  rights to clear and minimal Content-ID risk.
- Verdict: **truly CC0**, safe to vendor a subset with the LICENSE
  file kept alongside.

## Mixing rule (wired into reel crons 2026-12-16)

1. Cue types map to manifest `cue` field
   (whoosh/pop/stamp/riser/tick/sting/paper); pick the file whose
   `use` matches the beat.
2. Placement: start each sound at `anchor_time - sync_at_s`
   (anchor = the word/frame the cue lands on).
3. Gain: storyboard cue `gain_db` (default −14, ticks −16);
   SFX peak ≤ −12 dBFS under voice; final loudnorm −14 LUFS.
4. Keep synthesised SFX as fallback if a file is missing; never
   block publish on SFX.

## Repo snapshot note
Audio WAVs are vendored in the live workspace but NOT in this GitHub
snapshot (snapshot push is UTF-8-only and .gitignore excludes *.wav).
Re-vendor: sparse-checkout only the 27 manifest source_paths + LICENSE
from https://github.com/wyzowl/sfx-kit (commit in manifest.json),
drop files flat into this folder, verify bytes/sha256 vs manifest.
