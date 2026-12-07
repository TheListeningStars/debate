# Rounds Tracker

Every round transcribed so far, plus a queue of rounds still to pull. Paths are relative to this folder.

**Status key:** `queued` (not started) · `raw` (machine transcript only) · `formatted` (laid out as a round/speech doc) · `analytics` (used in an analytics file) · `done` (all of the above)

---

## Transcribed

| # | Round | Event | Aff | Neg | Status |
|---|-------|-------|-----|-----|--------|
| 1 | Michigan KM vs MSU ST | 2016 NDT, policy, military presence topic | Michigan KM (Baudrillard K aff) | MSU ST | done |
| 2 | Harvard HS vs Michigan KM | 2016 NDT R5, policy | Harvard HS (plan aff) | Michigan KM (will-to-truth K) | raw + analytics |
| 3 | Vermont BL vs Michigan KM | Cal Swing 2, Octas, policy | Vermont BL | Michigan KM | raw + analytics |
| 4 | Swickle vs Layson | The Argument Institute demo, LD, ICC/Rome Statute topic | Spencer Swickle (Kantian constitutivism) | Harris Layson (set col K + ICC case turns) | done |
| 5 | Vontress vs Scopa | Practice demo, LD, space colonization topic | Vontress (indigenous Nepantla K aff) | Scopa (T + Baudrillard semiotics K + case) | done |
| 6 | Dartmouth CG vs Emory GY | UKRR 2026 R5, policy, arms sales | Dartmouth CG (Taiwan) | Emory GY (Pluriverse K, T, Hegel CP; 2NR K) | blockfile |
| 7 | Emory GY vs MSU LM | UKRR 2026 R6 | Emory GY (Ghosts K aff) | MSU LM (T, PIKs, Post-Truth K; 2NR T) | blockfile |
| 8 | Emory GY vs Michigan BS | UKRR 2026 R3 | Emory GY (Bataille K aff) | Michigan BS (T-FW, Cap K, DIB; 2NR T) | blockfile |
| 9 | Kansas OU vs Emory GY | NUSO 2026 R4 | Kansas OU (Taiwan) | Emory GY (Framed Democracy K, T-Reduce; 2NR both) | blockfile |
| 10 | Emory GY vs Michigan BS | NUSO 2026 Finals | Emory GY (The Jar K aff) | Michigan BS (T-FW, Marxism K, Do Stuff K, DIB; 2NR T) | blockfile |
| 11 | Emory GY vs Missouri State CN | NUSO 2026 R1 | Emory GY (Ghosts K aff) | MoState CN (Cap K, T-FW, DAs, CP; 2NR T + case) | blockfile |
| 12 | Emory GY vs Michigan AC | NUSO 2026 R3 | Emory GY (Ghosts K aff) | Michigan AC (T-FW, Ks, Epoche PIK; 2NR Epoche PIC + Empire K) | blockfile (aff won) |
| 13 | Swickle vs Strake JW | 2024 TOC LD Finals (WANA military presence topic) | AmHe Broward SS / Spencer Swickle (new Baudrillard aff, undisclosed) | Strake JW (T-FW, Ukraine DA, case; 2NR DA + case) | blockfile |
| 14 | Michigan AP vs Houston LR | 2014 NDT Quarters, policy, war powers topic | Michigan AP (revoke TK funding; creative lawyering / agonism) | Houston LR (T, Cripistan FW, Poems, Cripple PIC, Embodiment K; 2NR all but T-as-presumption) | blockfile (aff won, split) |
| 15 | Iowa EW vs Emory GY | Harvard 2026 Quarters, policy, arms sales | Iowa EW (Methodological Disloyalty K aff) | Emory GY (Presence K, T, Materialism K, Legibility K, case turns; 2NR narratives-of-injury PIC + T) | blockfile, speech order (neg won 3-0) |

### Files per round

**1. 2016 NDT: Michigan KM vs MSU ST**
- Raw: `transcripts/2016-NDT-MichKM-vs-MSU-ST_whisper.txt`, `transcripts/2016-NDT-MichKM-vs-MSU-ST_youtube-captions.txt`
- Formatted: `transcripts/2016 NDT - Michigan KM vs MSU ST (Round).docx` (Whisper text, uncorrected)
- Analytics: `transcripts/Baudrillard K Aff - Analytics.docx`

**2. 2016 NDT R5: Harvard HS vs Michigan KM**
- Raw: `transcripts/2016-NDT-R5-HarvardHS-vs-MichKM_youtube-captions.txt` (YouTube captions only, no Whisper pass)
- Formatted: none yet
- Analytics: `transcripts/Baudrillard K Aff - Analytics.docx`

**3. Cal Swing 2 Octas: Vermont BL vs Michigan KM** (aff won 3-0)
- Raw: `transcripts/CalSwing2-Octas-VermontBL-vs-MichKM_whisper.txt`
- Formatted: none yet
- Analytics: `transcripts/Baudrillard K Aff - Analytics.docx`

**4. Swickle vs Layson** (https://www.youtube.com/watch?v=_ikN76WmRPg, 58:18)
- Transcript: `transcript_swickle_vs_layson.md` (Whisper large-v3-turbo; spread speeches done at 0.5x, still rough)
- Analytics: `transcripts/Kant Aff vs Set Col K - Analytics (Swickle vs Layson).docx`

**5. Vontress vs Scopa** (recording cuts off before the decision)
- Raw: `transcripts/Space-Col-Demo-Vontress-vs-Scopa_youtube-captions.txt`
- Formatted: `transcripts/Space Col Demo - Vontress vs Scopa (Transcript).docx` (layout only), `(Round).docx` (speech-doc layout), `(Round, Corrected).docx` (caption errors fixed)
- Analytics: `transcripts/Nepantla K Aff vs Baudrillard - Analytics (Vontress vs Scopa).docx`

**6–12. Fall 2026 Emory GY rounds** (videos from Barkley Forum Videos; caselist ndtceda26)
- Each folder `rounds/<slug>/` holds: `caselist/` (both teams' open-source docs, .docx + .md), `transcript_whisper.txt`, `transcript_captions.txt` (when YouTube had captions), and `<Title> - Blockfile.md/.docx`.
- Slugs: `ukrr-r5-dartmouth-cg-v-emory-gy` (EXcbRNMl4jY), `ukrr-r6-emory-gy-v-msu-lm` (bzaEDFsgKJs), `ukrr-r3-emory-gy-v-michigan-bs` (iyJUWdcB2QE), `nuso-r4-kansas-ou-v-emory-gy` (V2klhle2OBY), `nuso-finals-emory-gy-v-michigan-bs` (JQEBaFvn6uA), `nuso-r1-emory-gy-v-mostate-cn` (mw3z-sVI26o), `nuso-r3-emory-gy-v-michigan-ac` (gen5PzAh0gk).
- Audio was deleted after transcription to save disk space.
- Round 13 slug: `toc24-finals-amhe-ss-v-strake-jw` (Hsf-kyVJChE). Aff cards matched from Swickle's earlier disclosed Baudrillard docs and the `Baudrillard/` camp files (see `caselist/extra/`).
- Consolidated Emory file: `Emory GY - Consolidated Blockfile.md/.docx` (rebuild with `rounds/_consolidated/build_emory_consolidated.py`).

**14. 2014 NDT Quarters: Michigan AP vs Houston LR** (https://www.youtube.com/watch?v=5GOB2WsJQSY, 3:57:02)
- Folder `rounds/ndt14-qf-houston-lr-v-michigan-ap/`: `transcript_whisper.txt`, `transcript_captions.txt`, `NDT 2014 Quarters - Michigan AP (Aff) v Houston LR (Neg) - Blockfile.md/.docx`.
- Caselist: 2013-14 isn't in the openCaselist API; docs come from the static archive at opencaselist13.paperlessdebate.com (`/<School>/<Debaters>+Aff.htm`, files under `/download/...`). Michigan cards from Pappas-Allen NDT R8 aff doc; Houston LR disclosed no neg docs, so their K shell is from teammates Lanning-Bockmon's GSU docs (`caselist/extra/`), plus their wiki cites (`Houston-LR-Neg-wiki-cites.txt`).

**15. Harvard 2026 Quarters: Iowa EW vs Emory GY** (https://www.youtube.com/live/KoITraFnMLw, 2:11:42)
- Folder `rounds/harvard26-qf-iowa-ew-v-emory-gy/`. Blockfile is laid out in speech order (1AC, CX, 1NC, ... 2AR, RFD), not by position.
- Caselist: Emory's `Emory-GaYo-Neg-4.-Harvard-Quarters` doc; Iowa disclosed no Harvard aff rounds, so the 1AC is from their UK Doubles doc (matches what was read). No cards were read after the 1NC.

### Other sources (not rounds)
- `transcripts/Running Baudrillard _ r_policydebate.pdf`: Reddit thread, fed into the Baudrillard analytics file
- `Baudrillard/`: camp files (Michigan 2016–2019, Wake 2017–2019) used for cards
- `Baudrillard 1AC.docx`, `Baudrillard K Aff - 1AC, 2AC, Extensions (Analytics).docx`: built aff files

---

## To do on existing rounds
- [ ] Round 2 (Harvard HS vs Michigan KM): run Whisper; build a formatted round doc
- [ ] Round 3 (Vermont BL vs Michigan KM): build a formatted round doc
- [ ] Round 1: corrected version (the current round doc keeps Whisper errors)
- [ ] Add source video URLs for rounds 1, 2, 3 and 5

---

## Queue: rounds to extract

Add one row per round. Fill in the link at minimum; the rest can wait until it's transcribed.

| Link | Event / round | Aff | Neg | Why it's useful | Status |
|------|---------------|-----|-----|-----------------|--------|
|      |               |     |     |                 | queued |
### Workflow for a new round (blockfile pipeline)
1. Add the link to the queue above.
2. Find both teams' disclosed docs: `python3 tools/caselist.py rounds <caselist> <School> <Team>`, then `download` into `rounds/<slug>/caselist/` and convert with `tools/docx2md.py`. (Needs `.caselist_token`; refresh with `tools/caselist_login.py`.)
3. Download audio + captions with `.venv/bin/yt-dlp`, then `tools/run_round.sh <slug>` (Whisper large-v3-turbo); delete the audio after.
4. Build the blockfile per `tools/BLOCKFILE_BRIEF.md`; verify with `tools/check_cards.py`; make the .docx with `tools/md2docx.py`.
5. Move the row up to **Transcribed**.
