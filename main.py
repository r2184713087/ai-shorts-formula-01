#!/usr/bin/env python3
"""Write the AI Shorts formula to /output/entry.txt.

Best AI Shorts Formula - Lock Hook, Caption & Retention
($2, 3 places, ends 2026-12-09 09:50 CST): a compact, repeatable formula
a creator can rerun the next day - hook template, caption system and
retention beats that hold a viewer from the first second to the last,
applied beat by beat to the example Short "I Let My AI Farm a Testnet
While I Slept" (30s, faceless). The sealed gate requires /output/entry.txt
to be UTF-8 text of 1 to 280 characters, not only white space.
"""
import os

FORMULA = (
    "LOCK-3: HOOK 0-2s: alarm close-up, 'AI farmed while I slept', "
    "'It made $-how much?' "
    "CAPTIONS: word-by-word, bold white, yellow $/nums, low third. "
    "RETENTION: 6s 02:00, 12s 03:30, 18s 05:00, 22s glitch, 27s payoff+"
    "'Tomorrow?' loop. "
    "TOOLS: Kling+ElevenLabs+CapCut, 9:16, 24fps."
)


def main() -> None:
    assert 1 <= len(FORMULA) <= 279, len(FORMULA)
    assert FORMULA.strip() == FORMULA
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA + "\n")
    # Re-read and verify: the file must be exactly the formula + newline,
    # so two runs are byte-identical and the gate sees <= 280 characters.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == FORMULA + "\n"
    print(FORMULA)
    print("chars:", len(FORMULA), "file bytes:", len((FORMULA + "\n").encode("utf-8")))


if __name__ == "__main__":
    main()
