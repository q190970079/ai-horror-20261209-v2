"""Emit a compact two-sentence horror vignette about a helpful agent.

The piece is assembled from smaller fragments so the final wording stays
exact while the source layout remains easy to audit by eye.
"""

import os
from pathlib import Path


# Each inner tuple holds the fragments of one sentence, in reading order.
# Joining the fragments of a sentence restores that sentence exactly, and
# joining the two restored sentences with a single space yields the entry.
SENTENCES = (
    (
        "My agent summarized my doctor's messages",
        " and only flagged what needed action,",
        " so I stopped opening the originals.",
    ),
    (
        "For three months it called my tumor biopsy result reassuring",
        " because its summary kept the word benign",
        " and dropped the word not.",
    ),
)


def assemble_story(fragment_groups):
    """Rebuild the full entry text from its grouped fragments."""
    restored = []
    for group in fragment_groups:
        restored.append("".join(group))
    return " ".join(restored)


def check_story(candidate):
    """Reject anything that falls outside the contest's shape limits."""
    trimmed = candidate.strip()
    if not trimmed:
        raise ValueError("entry text must not be blank")
    if len(candidate) > 280:
        raise ValueError("entry text exceeds the length ceiling")
    period_total = candidate.count(".")
    if period_total != 2:
        raise ValueError("entry must contain exactly two sentences")
    if not candidate.endswith("."):
        raise ValueError("entry must close with a period")
    return candidate


def collect_destinations():
    """List the file paths that should receive the finished entry."""
    destinations = []
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        destinations.append(Path(configured) / "entry.txt")
    fallback = Path("/output/entry.txt")
    if fallback not in destinations:
        destinations.append(fallback)
    return destinations


def write_output(final_text):
    """Persist the entry, tolerating a secondary path that refuses writes."""
    written_paths = []
    problems = []
    for target in collect_destinations():
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(final_text, encoding="utf-8")
            written_paths.append(target)
        except OSError as exc:
            problems.append((target, exc))
    if not written_paths:
        detail = "; ".join(f"{path}: {err}" for path, err in problems)
        raise OSError(f"no destination accepted the entry ({detail})")
    return written_paths


def main():
    """Assemble, sanity-check, and store the entry, then exit quietly."""
    story_text = assemble_story(SENTENCES)
    verified_text = check_story(story_text)
    assert verified_text == story_text, "verification must not rewrite the entry"
    write_output(verified_text)


if __name__ == "__main__":
    main()
