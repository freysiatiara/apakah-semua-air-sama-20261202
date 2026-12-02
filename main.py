"""Apakah semua air sama? -- one-line answer writer.

Writes a single line of Indonesian text answering whether all water is
the same (and why) to the output file the grader reads.

Stdlib only. No network, no tempfiles, no external files.
"""

import os

ENTRY = "Tidak\u2014air sumur bikin perut mules, air kemasan bikin dompet mules; yang sama cuma hausnya."


def resolve_output_path():
    """Resolve where the entry text goes.

    Priority: ENTRY_OUTPUT env var, then OUTPUT_DIR / MAKEFUN_OUTPUT_DIR
    (entry.txt inside), then /output/entry.txt, then a file next to this
    script (grader-style local runs). Never depends on the cwd.
    """
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    # Gate guard: the entry must be 1-140 characters and not only
    # whitespace, matching the competition gate before we write it.
    if not (1 <= len(ENTRY) <= 140) or not ENTRY.strip():
        raise SystemExit("entry fails the 1-140 character gate")
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    # Read-back check: what landed on disk must be exactly the entry.
    with open(path, "r", encoding="utf-8") as fh:
        if fh.read() != ENTRY:
            raise SystemExit("read-back mismatch: output differs from entry")


if __name__ == "__main__":
    main()
