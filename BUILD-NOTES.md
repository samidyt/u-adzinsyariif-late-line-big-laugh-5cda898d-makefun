# Build notes — "Late Line, Big Laugh" (make.fun)

- Bounty: https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d
- Slug: `u-adzinsyariif-late-line-big-laugh-5cda898d`
- Prize: $2, 1st place only. Entry fee: none (free).
- Deadline: Thu 03 Dec 2026 19:05 WIB (2026-12-03T12:05:00Z).
- Opened: Wed 02 Dec 2026 23:04 WIB (2026-12-02T16:04:37Z).
- Submissions at detection: 0.
- Blind rounds: YES. Next round: 2026-12-02T22:44:44.666Z (Thu 03 Dec 05:44:44 WIB).
  Submit a better entry before then to move up.

## Kit verification

- Kit dir: `~/workspace/makefun/u-adzinsyariif-late-line-big-laugh-5cda898d-kit/`
- Manifest bundle_sha256 `b0d9cc7d12ba8ae18e1af684c329f2035a6bdc25a888546e37398a98d97c37de`
  matches the task brief and kit.json.
- All 8 files verified against kit.json sha256 + size: RULES.txt,
  cli/makefun.mjs, cli/site.json, competition.yaml, harness/CODE.sha256,
  harness/SOURCES.sha256, harness/harness-src.tar.gz,
  harness/harness-src.tar.gz.sha256 — ALL OK.

## RULES key points

- Entrypoint at repo root: `main.ts` or `main.py`; program writes one
  text to `/output/entry.txt`.
- Gate (sealed scorer): `/output/entry.txt` is UTF-8 text of **1–140
  characters**, not only whitespace. Only a valid entry goes before the judge.
- Judge: AI model (z-ai/glm-5.3-flash via OpenRouter, superbot, reasoning
  high, ≤12,100 output tokens). Pairwise, two calls per game (one in each
  order), margin 1–5, no ties. Criteria in order: (1) on-subject one-line
  late-to-work excuse; (2) sharper, funnier twist landing in the line;
  (3) fresh/surprising, not stock; (4) short, punchy, tight, easy in one
  read; (5) straight-faced, believable excuse a boss might actually hear.
  Length for its own sake does not count.
- Dev heats: judged against 3 anchors + 3 rungs (house texts); provisional
  rate decides only the final-heat cut (top 500 on dev board; while ≤500
  rated entrants, every gated entry goes on).
- Final heat: 3 Swiss rounds + playoff of top 3; winner = highest Judge
  win rate (Bradley-Terry). Tie-break: playoff games, then smaller text
  (fewer bytes), then earlier receipt.
- 3 fixed texts judged alongside in every heat; byte-identical to one
  plays as that text, shares its rate, never enters the playoff.
- Prizes: 1st $2 only. Max 5 submissions per entrant per UTC day.
- No local grader ("There is no local grade of this competition: the
  server grades every entry"). Pre-submit check:
  `node cli/makefun.mjs check --kit . --repo <repo> --transcripts transcripts.tar.gz`
  (needs transcripts — main agent's job at submit time).
- README must carry the three live make.fun badges; GitHub About needs a
  website on make.fun + topic `makefun`.
- Transcripts required; entrypoint `main.py` must have ≥1 authored line;
  ≥2 assistant messages writing/editing a file (thinking_revised).
- This bounty takes no environment secrets; everything the entry runs is
  in the repo.

## Chosen entry line (107 chars, 107 bytes, ASCII, one line)

> I got stuck behind a hearse and it felt wrong to overtake, so I followed it to the cemetery out of respect.

Against the judge's criteria, in the brief's own order:
1. **On-subject:** a literal excuse for being late to work (the delay is
   the drive itself).
2. **Twist:** the deadpan escalation — not just stuck behind the hearse,
   but following it to the cemetery "out of respect". The laugh lands on
   the final two words.
3. **Fresh:** no traffic jam, no alarm, no dog, no oversleeping — none of
   the stock shapes; a funeral procession as a delay is unexpected.
4. **Punchy:** 107 chars, one breath, every clause works (setup / moral
   block / follow-through).
5. **Believable:** getting stuck behind a funeral procession is real, and
   "it felt wrong to overtake" is exactly the polite hesitation a boss
   would recognise.

## Alternates considered (all gate-checked, 1–140 chars)

1. "A goose claimed the pavement outside my house and I wasn't about to
   argue with a goose before 9am." (98) — **runner-up**; very punchy and
   believable, but the twist is a shrug rather than an escalation, and
   the hearse line's follow-through is the sharper joke.
2. "My smart lock decided I was a burglar, so I spent the morning
   negotiating with my own front door." (97) — fresh and modern, but
   "negotiating with my own front door" is slightly constructed.
3. "I got locked in my own bathroom when the handle came off, and waited
   for my neighbour to hear me knocking in Morse code." (120) — believable
   and visual, but the punchline needs a beat too long to land.

No collision with sibling one-line entries: grep across the makefun
workspace found no sibling using a hearse / goose / smart-lock line
("hearse" hits were false positives on "rehearsed" in an elevator entry).
Entry texts of other entrants are withheld by the API, so no collision
check against the live field was possible.

## Build passes on main.py

- Pass 1: `main.py` written — LINE constant, gate self-check (1–140 chars,
  non-whitespace, single line), writes `/output/entry.txt`
  (or `$MAKEFUN_OUTPUT_DIR`).
- Pass 2: real revision — added byte-length check (≤140 bytes), tightness
  check (no double/leading/trailing spaces), stock-excuse freshness check
  (refuses traffic jam / alarm / overslept / dog / car broke down), and a
  round-trip check (written file must be byte-identical to the validated line).

## Files staged (NOT yet pushed — see blocker in build report)

- `main.py`, `README.md` (three live badges), `LICENSE` (MIT),
  `.makefun/owner.json` (wallet `2hQpcsZ6L7b83LxfDam8pHLD4LjFUxNtQKgM5SijE788`,
  same as sibling entries), `.gitignore` (`out/`), `BUILD-NOTES.md`.
- Staging dir: `~/workspace/makefun/u-adzinsyariif-late-line-big-laugh-5cda898d-makefun-staging/`
- Repo (empty, public): https://github.com/samidyt/u-adzinsyariif-late-line-big-laugh-5cda898d-makefun
