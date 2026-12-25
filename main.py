"""One Image Prompt That Always Works.

Writes a two-line entry to /output/entry.txt (falling back to
output/entry.txt when /output is not writable):

  Line 1: a reusable image-generation prompt (at most 140 characters)
          that can be pointed at many different subjects. Swap the
          bracketed subject for anything -- a person, a product, an
          animal, a building -- and the framing still holds: subject
          off-center at eye level, dawn light from the left, a worn
          setting behind it.
  Line 2: the one concrete visual detail the prompt forces --
          golden dust motes in the light shaft. The
          side light the prompt sets up is exactly what makes that
          detail appear, so the picture always carries one specific,
          believable trace of a real place and moment.

No generic quality words; the prompt leans on concrete nouns instead.
Standard library only.
"""

import os

PROMPT = (
    "[Subject] off-center, eye level, dawn light from left, "
    "worn setting, golden dust motes in the shaft"
)
DETAIL = "golden dust motes in the light shaft"

ENTRY = PROMPT + "\n" + DETAIL + "\n"


def main() -> None:
    """Write the two-line entry, preferring /output/entry.txt."""
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or output/")


if __name__ == "__main__":
    main()
