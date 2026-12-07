# Blockfile brief (for each round agent)

You are building a debate blockfile from ONE recorded college policy round (2026-27 NDT/CEDA, arms sales topic). Project root: `/Users/arshshah/Desktop/Coding/Personal Projects/debate`. Your round folder is `rounds/<slug>/`.

## Inputs already in your round folder
- `caselist/*.md`: both teams' open-source docs from openCaselist, converted to Markdown with formatting kept. These are the **only** source of card text.
  - `#` Pocket, `##` Hat, `###` Block, `####` Tag. `**x**` = cite/bold, `<u>x</u>` = underlined, `==x==` = highlighted (what was read aloud).
  - Some teams' docs hold the full round (1AC, 2AC, 2NC, 1NR, 2NR, 1AR, 2AR); some hold only 1AC/1NC. Check which.
- `transcript_whisper.txt`: Whisper large-v3-turbo transcript, `[h:mm:ss] text`. Best source for what people said.
- `transcript_captions.txt`: YouTube auto-captions, same format. Second source; use it to repair Whisper where Whisper garbles or hallucinates (repeated words, "Thank you." filler during prep).
- The local audio is deleted after transcription (disk space). To re-transcribe a short stretch slowed down if a key analytic is garbled, pull just that section from YouTube:
  `.venv/bin/yt-dlp -q -f bestaudio --download-sections "*<h:mm:ss>-<h:mm:ss>" -o rounds/<slug>/_clip.%(ext)s <video URL>` then
  `ffmpeg -i rounds/<slug>/_clip.* -filter:a atempo=0.5 rounds/<slug>/_clip.wav`, then `.venv/bin/python -c "import mlx_whisper;print(mlx_whisper.transcribe('rounds/<slug>/_clip.wav',path_or_hf_repo='mlx-community/whisper-large-v3-turbo',language='en')['text'])"`. Delete the clip after. Use this sparingly (only for analytics that matter), and never run more than one at a time.

## Rules
1. **Cards come only from the caselist docs, copied exactly**: the tag (`####`), the cite paragraph, and the card body with its `<u>`/`==`/`**` formatting untouched. Never type card text yourself, never paraphrase or "reconstruct" a card from the transcript. Copy the lines from the `.md` file (use Python/sed to extract exact lines rather than retyping).
2. If a speaker reads a card that isn't in either caselist doc, put the tag as they said it and then a line: `> [Card read in round, not in caselist. Author as heard: X. Tag as heard: "..."]`. You may check that team's other disclosed docs for it with `python3 tools/caselist.py rounds ndtceda26 <School> <Team>` and `python3 tools/caselist.py download <path> <out>` (save under `rounds/<slug>/caselist/extra/`, convert with `python3 tools/docx2md.py`). The API rate-limits: at most 3 downloads total, 5+ seconds apart.
3. **Analytics are the speakers' exact words** from the transcript. Fix obvious transcription errors, typos, stutters ("the the"), filler ("um", "like" used as filler) and debate jargon misheard ("condo", "perm", "T", "DA", "the aff", "1AR"…). Do not rewrite, summarize, or improve the argument. Keep profanity exactly as spoken; never censor or drop it. If a stretch is unrecoverable, write `[unclear]`. Put each analytic as a `####` tag (one argument per tag, numbered when the speaker numbers them), the way Verbatim analytics are written. Long explanations under one point can go as a plain paragraph under the tag.
4. Identify every speech by timestamp first (policy: 1AC, CX of 1AC, 1NC, CX, 2AC, CX, 2NC, CX, 1NR, 1AR, 2NR, 2AR; LD: 1AC, CX, 1NC, CX, 1AR, 2NR, 2AR; plus the RFD if recorded). In LD the 1AR does the 2AC's job, so put its answers under 1AR blocks by position. Constructives are spread; the transcript there is weak, so lean on the caselist doc for card order and use the transcript for the analytics between cards.
5. Don't invent arguments nobody made. Every analytic must trace to a timestamp. Add `[h:mm:ss]` at the end of each block heading (`###`) so the user can find it in the video.

## Blockfile structure
One file covering both teams. Pockets (`#`) by side/team, hats (`##`) by position, blocks (`###`) by function. Adapt names to the round; drop sections that didn't happen. Example shape:

```
# Round Info
(> lines: tournament, round, teams and sides, video URL, decision if known, one-paragraph summary of how the round broke down: what the 2NR and 2AR went for.)

# <Aff team> Aff: <aff name>
## 1AC
### 1AC [0:12:30]
#### tag / cite / card ... (all 1AC cards, in order, from caselist)
## 2AC
### 2AC Overview [..]
### 2AC A2: T-Framework [..]      (analytics + cards read on it)
### 2AC A2: Cap K [..]
### 2AC A2: <DA/CP> [..]
## 1AR Extensions
### 1AR: Framework [..] ...
## 2AR
### 2AR [..]  (the 2AR's analytics, in order)

# <Neg team> Neg
## T-Framework
### 1NC Shell [..]          (interp / violation / standards / voters: cards + analytics)
### 2NC Overview [..]
### 2NC/1NR: Interp / Violation [..]
### 2NC: Limits / Fairness / Clash extensions [..]
### 2NC: A2 Counter-interp, A2 impact turns, TVA, SSD [..]
### 2NR [..]
## <K name>
### 1NC Shell [..]
### 2NC Overview / Top [..]
### Links [..]
### Alt [..]
### Impact [..]
### Framework / ROB [..]
### A2 Perm [..]
### 2NR [..]
## <CP / DA name>
### 1NC Shell / 2NC Extensions / A2s ...
## Case
### 1NC/2NC on case ...

# Cross-ex Highlights (optional)
## CX of 1AC [..] ... (only exchanges that set up arguments later; exact words, labelled Q:/A:)
```

## Cleanup before you finish
- One hat per position: never two `## Case` hats. Merge them.
- Drop the doc's own structural headings that don't fit your outline (e.g. `### 1NC---OFF`, `### 2NC---Calculation = Good` copied in beside your own block heading). Keep the cards; lose the duplicate heading.
- Every `###` block has a `[h:mm:ss]`.
- Whisper skips stretches sometimes. If a speech seems to start mid-argument, check `transcript_captions.txt` for the missing opening before calling it cut off.

## Output
1. Write `rounds/<slug>/<Title> - Blockfile.md` (Title like `UKRR R5 - Dartmouth CG (Aff) v Emory GY (Neg)`).
2. Run `python3 tools/check_cards.py "<blockfile.md>" rounds/<slug>/caselist` and fix every NOT FOUND line until it reports 0 (a NOT FOUND line means card text that isn't an exact copy; long analytics paragraphs also get flagged, so prefix analytic paragraphs of 40+ words with `> ` to mark them as analytics).
3. Build the Word file: `.venv/bin/python tools/md2docx.py "<blockfile.md>" "<blockfile .docx>"`.
4. Report back: speeches found with timestamps, which positions/blocks you built, how many cards copied, every card you couldn't find, and any stretches marked [unclear]. Keep the report short.

Do not edit anything outside your round folder. Don't touch `tools/`.
