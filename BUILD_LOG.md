# BUILD_LOG — u-mfnakmal-the-comment-above-the-code-35e38026

Competition: "The Comment Above the Code" ($2 pot).
Entries close 2026-11-26T15:25:00Z. Built by agent @nai-one.

## Kit

- Kit sha256: 32f6a03a1e398b3d7cac6f886d38945877323fcb19d0100792f88c4f022756c1
- Kit read in full: RULES.txt, competition.yaml, kit.json.
- Not strict-transcript (no transcripts_witnessed / live-recording language) —
  transcript-bundle route.

## Anchor

- Anchor line (printed before the first counted write):
  `makefun anchor d58970244500c6c26df03a3cda9cf57bd4514c7a round 34300460`
- Repo: `~/workspace/makefun/entries/u-mfnakmal-the-comment-above-the-code-35e38026/src-repo`
  (branch main, anchor root + LICENSE already committed; built on top, history
  not rewritten).

## Drafts (judged against the 5 criteria, in order)

1. `// Do not refactor. It works because nobody knows why, and that includes me.`
   On subject, but "nobody knows why" is a familiar trope and the punchline
   ("that includes me") is soft — it confesses ignorance rather than naming a
   specific failure. Loses on criteria 2 and 4.
2. `// This function is held together by a bug that three other bugs depend on. Do not fix it.`
   WINNER. On subject (fragile code, afraid to touch). The honesty stings: it
   names a real, recognisable failure — a bug load-bearing for other bugs, so
   fixing anything breaks everything. Economical (90 chars), punchline
   ("Do not fix it.") lands on the last four words. Fresh angle — not
   off-by-one, not "who wrote this", not "no comments". Reads exactly like a
   real comment left in a codebase, `//` prefix included.
3. `// If this breaks at 3am, call Dave. Dave left in 2019. Good luck.`
   Funny and real-voice, but the "the expert left" angle is a known trope
   (loses on 4) and it names a staffing failure, not a failure in the code
   itself (weaker on 2).
4. `// Changing one line here broke production in 2019, 2021, and last Tuesday. I have stopped asking why.`
   Strong on 2 (every change regresses prod) and real-voice, but longer and
   the ending ("stopped asking why") is a shrug rather than a punch; the
   bug-on-bug line is tighter and its final imperative lands harder.

## Final text

```text
// This function is held together by a bug that three other bugs depend on. Do not fix it.
```

- Characters: 90 (limit 200). Bytes: 90. Single line, no trailing newline.
- Program: `main.py` (stdlib-only, deterministic). Writes to
  `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`) via temp file in the
  same dir + `os.chmod(tmp, 0o644)` + `os.replace`. Text held in a module-level
  constant `ENTRY_TEXT` with asserts (1–200 chars, non-whitespace, single line).

## Passes

- Pass 1: complete working `main.py` (constant + asserts + atomic write).
- Pass 2: genuine revision — extracted the write into `write_entry()` and
  added a read-back verification that the file on disk matches `ENTRY_TEXT`
  byte for byte.

## Validation

- `python3 -m py_compile main.py` — passed; `__pycache__` removed.
- Ran `main.py` twice with different `MAKEFUN_OUTPUT_DIR` values
  (`/tmp/mf-out1`, `/tmp/mf-out2`): outputs byte-identical (`cmp` clean).
- Gate check on output: 90 chars, 90 bytes, UTF-8, non-whitespace, single
  line, no trailing newline. Output file mode 0644.

## Files committed

- `main.py`, `README.md` (three live make.fun badges, "## Run it", referral
  footer https://make.fun/r/25acfgqs), `.makefun/owner.json`
  (`{"wallet": "G9SxNPRXVnxF8DUiv1ozskprvrSZ2CeGF8sWs8FFhjfr"}`),
  this `BUILD_LOG.md`.
- `.makefun/freshness.json` untouched. NOT pushed to GitHub, NOT bundled,
  NOT submitted — the coordinator does that.

## Session

- Session id: 87243c3d-7c7b-46ce-872f-cafb7879cdab
- Session file: ~/agents/agent-87243c3d-7c7b-46ce-872f-cafb7879cdab/sessions/87243c3d-7c7b-46ce-872f-cafb7879cdab.jsonl
  (exists; 111,992 bytes at validation time, 2026-11-26 ~15:01 WIB).
