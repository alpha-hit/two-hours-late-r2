"""Two Hours Late, One Perfect Excuse -- round-2 entry.

Brief: one believable but ridiculous text to the boss after waking up
two hours late, 25 words max (gate: 1-180 UTF-8 chars in entry.txt).
Judge weighs, in order: on-scenario text to the boss, funniest,
most relatable panic, most original (no stock alarm line), believable.

Three original candidates drafted in-session:
1. "Sorry boss, woke two hours late convinced it was Saturday, made
   pancakes, then saw 14 missed calls. Leaving now -- syrup, shame,
   everything." (22 words)
   Rejected: Saturday-confusion is a well-worn angle in a huge field,
   and the pancake detour makes the sender sound oddly unhurried.
2. "Boss, my phone updated overnight and moved me two time zones
   west; technically I'm early in Denver. Unfortunately, my desk
   isn't. Leaving now." (23 words)
   Rejected: cleverly accounts for exactly two hours, but it is a
   quip, not a flustered text -- low relatability, low believability,
   and it never says the sender actually woke up late.
3. "Boss, just woke up two hours late, fully dressed, badge in hand,
   toothpaste on my chin. My body got ready without me. Coming now."
   (24 words)
   CHOSEN: explicit two-hours-late waking, a concrete absurd image
   (dressed, badge, toothpaste) anyone who has run on autopilot
   recognises, a fresh body-without-me twist instead of the stock
   alarm excuse, and it still reads like a real panicked text.
"""

import os

ENTRY = (
    "Boss, just woke up two hours late, fully dressed, badge in hand, "
    "toothpaste on my chin. My body got ready without me. Coming now."
)


def check_gate(text: str) -> None:
    """Fail loudly rather than ship a text the sealed gate would void."""
    words = len(text.split())
    chars = len(text.encode("utf-8"))
    if not 1 <= chars <= 180:
        raise ValueError(f"entry is {chars} bytes, gate allows 1-180")
    if words > 25:
        raise ValueError(f"entry is {words} words, brief allows 25 max")
    if "two hours late" not in text or not text.startswith("Boss"):
        raise ValueError("entry must be a boss text about waking two hours late")


def main() -> None:
    check_gate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
