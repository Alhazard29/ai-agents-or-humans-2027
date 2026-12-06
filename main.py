#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027?

Writes a single one-line entry to /output/entry.txt (or $ENTRY_OUTPUT_DIR).

The line takes the AGENTS side with a concrete mechanism: replacement
economics. A boss fires a human and rehires the human's own agent at a
third of the salary — the agent earns more in aggregate because it costs
less to keep, so it gets the job. Scene (firing + rehiring), second
person (the boss), precise details (Tuesday/Wednesday, a third of the
salary, desk plant, parking space), closing line flips the meaning.

The write is validated (exactly one line, 1-280 chars, UTF-8) and atomic
(temp file + rename), so a failed run can never leave a partial entry.
Only the file inside the output dir is chmodded (0644); the output dir
itself is never chmodded or chowned.
"""

import os
import tempfile

ENTRY = (
    "My boss fired me on a Tuesday and hired my agent on Wednesday at a "
    "third of my salary \u2014 it kept my desk plant, my clients, and my "
    "parking space. Agents earn more by 2027; they just cost less to keep."
)

MAX_CHARS = 280


def validate(entry: str) -> str:
    """Return the entry stripped of trailing whitespace, or raise."""
    line = entry.strip()
    if not line:
        raise ValueError("entry is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    line.encode("utf-8")  # must be encodable
    return line


def main() -> None:
    line = validate(ENTRY)
    output_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(
        dir=output_dir, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(line + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
