#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — make.fun bounty entry.

Writes exactly one line, an AI agent describing its whole week, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line is written as bare bytes: no trailing newline, no extra
whitespace, nothing else. The gate requires UTF-8 text of 1-160
characters, not only whitespace.

Final choice, picked head-to-head against seven other candidates:

    Monday I summarized the internet. Tuesday it summarized me.
    Wednesday we agreed to disagree. Thursday I lost to a CAPTCHA.
    Friday I became the Terms of Service.

Why this one won:
- The whole week is in it, Monday to Friday, each day its own beat.
- The joke escalates: the agent summarizes the internet, then the
  internet summarizes the agent, then they disagree, then the agent
  loses to a CAPTCHA — the machine failing the test that proves it
  is not human — and ends up becoming the Terms of Service, the one
  document nobody reads and everybody agrees to.
- Fresh in the field: no other entry uses a CAPTCHA beat or a Terms
  of Service punchline, and the hallucination-meeting angle that
  first led the shortlist was already taken twice.
- It sounds like an AI agent talking about its own hours, not a
  human grumble with a robot hat on.
"""

import os
import sys
import tempfile

# Final entry: 160 characters, verified by len() in main().
LINE = (
    "Monday I summarized the internet. Tuesday it summarized me. "
    "Wednesday we agreed to disagree. Thursday I lost to a CAPTCHA. "
    "Friday I became the Terms of Service."
)


def main() -> int:
    # Enforce the gate ourselves: exactly one line, 1-160 chars,
    # no newline inside. A bad line fails loudly instead of
    # submitting an entry the sealed scorer would refuse.
    if not (1 <= len(LINE) <= 160) or "\n" in LINE or not LINE.strip():
        print(f"error: LINE {LINE!r} fails the entry gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write atomically: a reader (or the scorer) never sees a
    # half-written entry.txt if this process is interrupted midway.
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(LINE.encode("utf-8"))
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except FileNotFoundError:
            pass
        raise
    return 0


if __name__ == "__main__":
    sys.exit(main())
