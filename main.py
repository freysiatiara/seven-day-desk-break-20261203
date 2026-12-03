"""Seven-Day Desk-Break Plan entry.

Writes one short day-by-day seven-day desk-break plan for office
workers to /output/entry.txt (or the path given by the environment).
Stdlib only.
"""

import os

ENTRY = """7-Day Desk Break - 5 min/day, no equipment, at your desk.
Mon 10:00 Reset: shoulder rolls 10x; chin tucks 10x (5s); gaze far 20s; sit tall; breathe 4-4-4-4 x4.
Tue 11:00 Neck: neck half-circles 5x each way; ear to shoulder, hold 10s/side; blink 10x, gaze far 20s; shoulders down; 4 slow breaths.
Wed 14:00 Back: seated twist 15s/side; overhead reach 10s; stand, hands on hips, arch 5s x3; gaze far 20s; breathe in 4, out 6 x4.
Thu 10:30 Hands: wrist circles 10x each way; finger spreads 10x; palm press 10s; gaze far 20s; sit tall; breathe 4-4-4-4 x4.
Fri 15:00 Legs: seated march 20x; ankle circles 10x each way; calf raises 10x; gaze far 20s; feet flat; breathe in 4, out 6 x4.
Sat 10:00 Full body: neck circles 5x each way; shoulder rolls 10x; seated twist 15s/side; gaze far 20s; stand tall; 4 slow breaths.
Sun 18:00 Wind-down: shoulder rolls 5x; chin tucks 5x (5s); gaze far 20s; drop shoulders, relax jaw; breathe in 4, out 6 x6."""


def resolve_output_path():
    """Resolve the output file path from the environment, else default."""
    if "ENTRY_OUTPUT" in os.environ:
        return os.environ["ENTRY_OUTPUT"]
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    out = resolve_output_path()
    # Validation guard: gate is 1-1000 UTF-8 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 1000, "entry length out of gate range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)
    # Read-back verification: confirm what landed on disk is byte-for-byte
    # the intended entry, and that the mode is 0644 after chmod.
    with open(out, "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), "read-back mismatch"
    assert (os.stat(out).st_mode & 0o777) == 0o644, "output mode not 0644"


if __name__ == "__main__":
    main()
