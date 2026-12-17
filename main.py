"""Self-incriminating bug subject line: drafts, gate check, pick, write /output/entry.txt.

Judge brief, in order: (1) a bug-report subject line whose reporter is obviously to
blame, (2) funny to someone who never opened a bug tracker, (3) the blunder is
unmistakable from the line alone, (4) one breath, turn on the last words,
(5) a concrete, fresh mistake. Gate: UTF-8, 1-200 characters, not blank.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

CAP = 200

# Eight drafts, each a different angle. (angle, subject line)
CANDIDATES = [
    # Pass 2: "glitch:" makes it a ticket that blames the GPS, so the reporter never noticed it was them.
    # Review 66510255: "Bug:" prefix; kept to one sentence (the brief rules out a second), turn on "to Nevada".
    ("ignored instruction, distance", "Bug: GPS has said 'make a U-turn' nonstop from Ohio to Nevada."),
    ("face unlock", "Face ID stopped recognizing me right after I shaved off my eyebrows for a bet"),
    ("alarm AM/PM", "Alarm app failed to wake me for my 6:40 flight, which I set for 6:40 PM"),
    ("budget app", "Budgeting app says I'm broke, must be a glitch, I only bought what was on sale"),
    ("robot vacuum", "Robot vacuum keeps avoiding the living room ever since I taped a 'Keep Out' sign to it"),
    ("smart lock", "Smart lock app won't open the front door, phone is locked inside with the cat"),
    ("step counter", "Fitness tracker logged 31,000 steps during my 3-hour nap on the washing machine"),
    ("password", "App keeps rejecting my password even though I typed it exactly like the sticky note says: 'new one'"),
]

PICK = 0  # editorial choice: one breath, ordinary, and the blame lands on "to Nevada"


def gate_ok(text: str) -> bool:
    return 1 <= len(text) <= CAP and text.strip() != "" and "\n" not in text


def main() -> None:
    for angle, line in CANDIDATES:
        print(f"{len(line):4d} {'ok ' if gate_ok(line) else 'BAD'} {angle}: {line}", file=sys.stderr)
    line = CANDIDATES[PICK][1]
    if not gate_ok(line):
        sys.exit(f"picked line fails the gate ({len(line)} chars, cap {CAP})")
    out_dir = os.environ.get("ENTRY_OUT_DIR", "/output")  # local runs point this elsewhere
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
