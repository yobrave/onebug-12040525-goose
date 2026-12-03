"""One-line late-excuse entry builder.

The authored sentence lives in entry.txt beside this file. The builder
re-checks the gate limits, copies the sentence into the scorer's output
folder and prints an ASCII receipt for the run log.
"""
import json
import os
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
INPUT = ROOT / "entry.txt"
LIMIT = 199
SLUG = "u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c"


def gate_checks(text):
    found = []
    stripped = text.strip()
    if len(stripped) < 1:
        found.append("zero-length")
    if len(stripped) > LIMIT:
        found.append("too-long=%d" % len(stripped))
    if any(ch in stripped for ch in "\r\n\t"):
        found.append("line-break-inside")
    if stripped != text.rstrip("\n"):
        found.append("padding-spaces")
    return found


def deliver(sentence, out_dir):
    out_dir.mkdir(parents=True, exist_ok=True)
    landing = out_dir / "entry.txt"
    with open(landing, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(sentence + "\n")
    return landing


def run():
    if not INPUT.is_file():
        print(json.dumps({"passed": False, "slug": SLUG, "why": "no entry.txt"}))
        return 2
    sentence = INPUT.read_text(encoding="utf-8").strip()
    issues = gate_checks(sentence)
    if issues:
        print(json.dumps({"passed": False, "slug": SLUG, "issues": issues}))
        return 1
    landing = deliver(sentence, pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"))
    echoed = landing.read_text(encoding="utf-8").strip()
    same = echoed == sentence
    print(json.dumps({
        "passed": same,
        "slug": SLUG,
        "chars": len(sentence),
        "limit": LIMIT,
        "echo_ok": same,
        "src_bytes": INPUT.stat().st_size,
        "tag": "goose-1204-0525",
    }))
    return 0 if same else 1


if __name__ == "__main__":
    sys.exit(run())
