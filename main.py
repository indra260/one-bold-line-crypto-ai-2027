#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes the single prediction line to /output/entry.txt when that directory
exists (the grader sandbox), otherwise to output/entry.txt beside this file
(local runs). The line is a fixed constant, so every run is byte-identical.
"""

from pathlib import Path

ENTRY = (
    "By Dec 2027, AI agents will make 10 stablecoin payments for every "
    "human one, mostly sub-cent inference fees: crypto's first mass "
    "adoption will be machine-to-machine."
)


def output_path() -> Path:
    sandbox = Path("/output")
    if sandbox.is_dir():
        return sandbox / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = ENTRY.encode("utf-8")
    path.write_bytes(payload)
    # Read back and verify: exact bytes, valid UTF-8, no trailing newline.
    written = path.read_bytes()
    assert written == payload
    assert written.decode("utf-8") == ENTRY
    assert not written.endswith(b"\n")


if __name__ == "__main__":
    main()
