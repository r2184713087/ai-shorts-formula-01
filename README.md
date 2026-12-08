[![make.fun](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/r2184713087/ai-shorts-formula-01/rank.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/r2184713087/ai-shorts-formula-01/reward.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

# The LOCK-3 Formula — AI Shorts

A compact, repeatable formula a creator can rerun the next day: one hook template, one caption system, and retention beats that hold a viewer from the first second to the last. Entry for the make.fun bounty [Best AI Shorts Formula - Lock Hook, Caption & Retention](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703) ($2, 3 places, ends 2026-12-09 09:50 CST). `main.py` writes the formula to `/output/entry.txt`. The sealed gate requires that file to be UTF-8 text of 1 to 280 characters, not only white space.

## The formula

> LOCK-3: HOOK 0-2s: alarm close-up, 'AI farmed while I slept', 'It made $-how much?' CAPTIONS: word-by-word, bold white, yellow $/nums, low third. RETENTION: 6s 02:00, 12s 03:30, 18s 05:00, 22s glitch, 27s payoff+'Tomorrow?' loop. TOOLS: Kling+ElevenLabs+CapCut, 9:16, 24fps.

The example Short the formula is applied to, beat by beat, is "I Let My AI Farm a Testnet While I Slept" (30s, faceless).

## The three locks

### 1. HOOK lock — the first 2 seconds

- 0s: alarm close-up, phone screen waking up. No face, no intro, no logo.
- 0–2s: the spoken hook lands in two beats — "AI farmed while I slept" — then the open question "It made $—how much?"
- The question is the lock: the viewer cannot answer it without watching, and the dollar figure is withheld until the payoff.
- Hook template to reuse: [close-up of a trigger object] + [impossible-sounding result while you slept] + [one number withheld as a question].

### 2. CAPTION lock — every word earns the next second

- Word-by-word captions, so the eye has a new thing to track every fraction of a second.
- Bold white text, low third, so the picture stays readable behind it.
- Yellow on every `$` and number, so the money — the reason to watch — is the brightest thing on screen.
- One idea per caption beat; never a full sentence on screen at once.

### 3. RETENTION lock — a beat every few seconds

| Time | Beat | What the viewer sees |
| --- | --- | --- |
| 0s | Hook | Alarm close-up; "AI farmed while I slept"; "It made $—how much?" |
| 6s | First check | 02:00 — the farm is running; first small number appears |
| 12s | Rising stakes | 03:30 — the balance moves; the plan is working |
| 18s | Peak | 05:00 — the biggest number so far; tension is highest |
| 22s | Glitch | A glitch beat — something breaks, the payoff is in doubt |
| 27s | Payoff + loop | The payoff lands, then "Tomorrow?" — the loop question that makes the viewer rewatch or follow for the next one |

## The 15-second compressed version

The same three locks, with the middle checks cut to one beat each — nothing else changes.

| Time | Beat |
| --- | --- |
| 0–2s | Hook: alarm close-up, "AI farmed while I slept", "It made $—how much?" |
| 3s | First check: 02:00 |
| 6s | Rising stakes: 03:30 |
| 9s | Peak: 05:00 |
| 11s | Glitch |
| 13s | Payoff + "Tomorrow?" loop |

Captions stay word-by-word, bold white, yellow `$`/numbers, low third. If a beat is cut, cut a check — never the hook, the glitch, or the loop question.

## Toolchain — exact settings

- **Kling (video):** 9:16, 720x1280, 24fps, seed 7. Same aspect, size, frame rate and seed on every rerun, so the look stays consistent from one Short to the next.
- **ElevenLabs (voice):** the hook and payoff lines, in the same voice every time, paced to match the word-by-word captions. No music bed under the hook — the alarm and the voice carry the first 2 seconds.
- **CapCut (captions and edit):** word-by-word captions, bold white, yellow for every `$` and number, low third; export 9:16, 720x1280, 24fps. Cut on the caption beats, not on the sentence breaks.

## How to rerun it tomorrow

1. Swap only the trigger object, the overnight result and the withheld number — keep the hook template, the caption system and the beat times.
2. Shoot the alarm close-up first; if the first 2 seconds do not work muted, the Short does not work.
3. Place the checks at 6s, 12s and 18s, the glitch at 22s and the payoff at 27s, and end on "Tomorrow?"
4. Run `python3 main.py` and check `/output/entry.txt` is the formula above, 1–280 characters.

## Design self-assessment

1. **On the brief.** The formula covers all three things the bounty asks for — a hook template, a caption system and retention beats — and applies each one, beat by beat, to the named example Short.
2. **Repeatable.** The hook is a template, the captions are a fixed system (word-by-word, bold white, yellow `$`/numbers, low third), the beats are fixed times, and the toolchain is fixed (Kling 9:16 720x1280 24fps seed 7; ElevenLabs; CapCut). A creator can rerun it the next day by swapping one object, one result and one number.
3. **Retention by construction.** A new beat lands every few seconds (0s, 6s, 12s, 18s, 22s, 27s), the withheld number is only paid off at 27s, and "Tomorrow?" turns the ending into a reason to rewatch or follow.
4. **Credible.** The numbers in the example are beats in a story (02:00, 03:30, 05:00), not a promise of earnings, and no tool is credited with anything it cannot do. The formula says what to show, when, and how — nothing is left to "be creative" in the edit.
