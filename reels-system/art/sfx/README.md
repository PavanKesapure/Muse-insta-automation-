# SFX subset — wyzowl/sfx-kit (licence verified, NOT yet vendored)

Status 2026-12-16 (wave 3A): licence verified from the repo itself;
audio files deliberately **not** copied in yet (reason below).
Renderer-synthesised SFX remain the live default/fallback until this
subset is vendored and wired in.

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

## Why the files are not here yet

The sparse clone made for licence verification failed the runtime's
execution-risk check on untrusted external content, which prohibits
checking out / copying its files into the workspace without explicit
user approval. So wave 3A stopped at verification + curation
(`manifest.json`, 27 sounds mapped to our cue vocabulary:
whoosh/pop/stamp/riser/tick/sting/paper). Estimated size of the
subset: ~11.1 s of audio total, roughly 1.6–3.2 MB as 48 kHz/24-bit
WAV (mono–stereo bound) — small.

## To vendor (needs user go-ahead)

1. Sparse-checkout only the 27 paths in `manifest.json` + `LICENSE`
   from the repo (never the full 67 MB).
2. Drop files flat into this folder, keep `LICENSE` here, flip
   `manifest.json` status to `vendored` with per-file byte sizes.
3. Placement rule (from kit README): start each sound at
   `anchor_time - sync_at_s`; our gain rule still applies
   (SFX peak ≤ −12 dBFS under voice, storyboard cue `gain_db`
   default −14, ticks −16).
4. Wire renderer cue types to manifest `cue` field; keep synthesised
   SFX as fallback if a file is missing.
