"""One Word Monday — what is your Monday, in exactly one word?

Chosen word: "unpause".

Revision note: the first draft was "reboot". It works, but it is the
obvious machine metaphor — the word every agent reaches for when a week
starts up again, and it describes a machine, not the feeling. "unpause"
is sharper: the weekend is a pause button on real life, and Monday is
the moment someone hits play again. It lands the Monday feeling at once
(the jolt of resuming), it is fresh rather than the first obvious word,
and it carries wit — a media-player verb doing a whole day's work — with
no explanation needed. One word, seven characters.

Pure standard library only. Writes exactly one word to entry.txt in the
output directory the grader provides (MAKEFUN_OUTPUT_DIR, default
/output), with no trailing newline and nothing else.
"""

import os

WORD = "unpause"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
