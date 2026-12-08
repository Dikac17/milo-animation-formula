# -*- coding: utf-8 -*-
"""Scene-Locked: The Milo Animation Formula.

Writes the locked Milo formula to /output/entry.txt, byte-exact,
with no trailing newline. Standard library only (os, sys).
"""

import os
import sys


def _chunks():
    """Yield the formula in logical pieces; joined with single spaces."""
    yield "MILO FORMULA: MILO THE ORANGE CAT AND THE RAIN LANTERN."
    yield "[LOCK-CAT \u2014 paste verbatim every scene, never paraphrase]:"
    yield '"Milo, small orange tabby, cream belly, white chest patch,'
    yield 'green eyes, pink nose, dark-tipped tail, head:body 1:1.2, soft fur."'
    yield "[SOUND \u2014 same levels always]: rain bed -18 LUFS;"
    yield "lantern hum 220Hz sine -24dB (off S1\u2013S2, on S3\u2013S5);"
    yield "piano+strings 60bpm -20dB; no dialogue, only purr/meow; mix -16 LUFS."
    yield "[USE]: LOCK-CAT + action + camera + light + SOUND."
    yield "[CHAIN]: ref sheet 3 angles \u2192 Kling 2.1 img2vid, seed 4177 locked,"
    yield "24fps, 1280x720, CFG 7, 5s/scene \u2192 Topaz 2x \u2192 DaVinci,"
    yield "one LUT teal/amber \u2192 Reaper."
    yield "[SCENES]: S1 Rainy Street \u2014 Milo under awning, wide,"
    yield "blue-grey rain, push-in. S2 Alley \u2014 low angle, follows drip-light."
    yield "S3 Lantern Shop \u2014 finds paper lantern, warm glow on."
    yield "S4 Lantern Lit \u2014 carries lantern home, tracking, glow in rain."
    yield "S5 Dawn \u2014 lantern at door, wide sunrise, rain stops, hum fades."
    yield "[QC]: frame 1 each clip vs ref sheet; re-render on drift."


def _assemble():
    return " ".join(_chunks())


def _validate(payload):
    if not isinstance(payload, str):
        raise ValueError("formula must be text")
    if not (1 <= len(payload) <= 1000):
        raise ValueError("formula length %d outside 1-1000 characters" % len(payload))
    if payload.strip() == "":
        raise ValueError("formula is only whitespace")
    return payload.encode("utf-8")  # raises UnicodeEncodeError if not UTF-8


def _emit(blob, target_dir="/output", name="entry.txt"):
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, name)
    handle = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        written = os.write(handle, blob)
        if written != len(blob):
            raise OSError("short write: %d of %d bytes" % (written, len(blob)))
    finally:
        os.close(handle)
    os.chmod(path, 0o644)
    return path


def main():
    try:
        blob = _validate(_assemble())
        _emit(blob)
    except Exception as exc:  # noqa: BLE001 - surface any failure
        sys.stderr.write("error: %s\n" % exc)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
