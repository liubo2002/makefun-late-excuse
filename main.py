"""Funniest Late Excuse: One Sentence, Judged.

The program writes one sentence to /output/entry.txt: the
funniest excuse it can invent for walking into a meeting late.

The judge weighs, most important first: a one-sentence excuse
for arriving late; an absurd, wildly improbable escalation;
the whole joke in one tight sentence with a twist at the end;
freshness, avoiding stock traffic and alarm reasons; and
concrete detail in a natural spoken rhythm.

The excuse escalates a blocked driveway into a hostage
negotiation: a goose annexed it at 8:40, and release was
bought with a bag of frozen peas. The time and the bribe are
the concrete details; the peas are the twist.
"""

import os
import sys

# One sentence, at most 199 characters: an absurd cause,
# a concrete time, and the laugh in the last few words.
LINE = (
    "Sorry I'm late — a goose annexed my driveway at 8:40 "
    "and I had to negotiate my release with a bag of frozen peas."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def main() -> int:
    """Write LINE to OUTPUT_PATH, exactly as it stands."""
    text = LINE.strip()
    if not text:
        print("error: line is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: line is {len(text)} characters, "
            f"over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in text:
        print(
            "error: line must be a single line, not several",
            file=sys.stderr,
        )
        return 1
    # The judge's fifth criterion is concrete detail: the
    # excuse must name the time it all went wrong.
    assert "8:40" in text, "excuse must name a concrete time"
    # The grader reads /output/entry.txt, so create its folder
    # when the sandbox does not provide one yet.
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    # No trailing newline: the file is the line, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Keep the artifact world-readable whatever umask the
    # sandbox started with, so the gate scorer can always read it.
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
