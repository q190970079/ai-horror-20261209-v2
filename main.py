"""Two-Sentence AI Horror v2 — make.fun entry.

Writes one two-sentence horror story to entry.txt. The dread is carried
by an agent's inbox triage: a summary that keeps reassurance and loses
the single word that made the result urgent.
"""

import os
from pathlib import Path

STORY = (
    "My agent summarized my doctor's messages and only flagged what "
    "needed action, so I stopped opening the originals. For three "
    "months it called my tumor biopsy result reassuring because its "
    "summary kept the word benign and dropped the word not."
)


def main() -> None:
    # Gate self-check: UTF-8 text of 1 to 280 characters, not only
    # whitespace; the judge brief also needs exactly two sentences,
    # so the story keeps exactly two terminal periods and no other
    # sentence-ending punctuation.
    assert 1 <= len(STORY) <= 280
    assert STORY.strip()
    assert STORY.count(".") == 2
    assert STORY.count("!") == 0 and STORY.count("?") == 0
    sentences = [part for part in STORY.split(".") if part.strip()]
    assert len(sentences) == 2
    payload = STORY.encode("utf-8")
    targets = {Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))}
    targets.add(Path("/output"))
    for directory in targets:
        try:
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "entry.txt").write_bytes(payload)
        except OSError:
            # The grader provides one writable output directory; a
            # second local target may not exist outside the sandbox.
            if str(directory) == os.environ.get("MAKEFUN_OUTPUT_DIR"):
                raise


if __name__ == "__main__":
    main()
