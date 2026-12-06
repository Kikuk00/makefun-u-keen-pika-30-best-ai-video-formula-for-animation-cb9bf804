"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Writes the compact, repeatable AI animation formula (<=1000 chars)
to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

ENTRY = """FORMULA: [CHAR]+[ACTION]+[SETTING]+[LIGHT]+[CAMERA]+[STYLE], seed 42. TOOLS: Midjourney v7 (ref), Pika 2.2 (video), ElevenLabs (voice), CapCut (edit), Epidemic Sound (music). WORKFLOW: 1)Lock sheet+ref 2)Gen stills 3)Animate 5s/scene 4)Add sound 5)QC frame-match 6)Export. CHAR LOCK: Milo=small orange tabby,big green eyes,blue knitted scarf,pink nose,white chest; milo_ref.png in every prompt, seed 42, same sheet verbatim. SOUND LOCK: ElevenLabs Milo warm meow voice only; friends one voice each; rain loop -18dB, piano 60bpm C-major, paws+lantern SFX, no other music. QUALITY LOCK: 9:16 1080x1920,24fps,Pixar-style 3D,soft warm light,motion 5/10,slow push-in,no fast cuts. NEG: no extra limbs,blur,text,watermark. S1: Milo walks alone,gentle rain,lantern unlit. S2: lantern glows warm gold,rain turns sparkles. S3: Milo shares light with friends under one big umbrella. CARRY: last frame=next first frame; reject any scene where scarf,eyes or seed drift; re-gen same seed, never a new seed."""

assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of range"
assert ENTRY.strip(), "entry must not be only whitespace"

import os
from pathlib import Path


def _output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    out_dir = _output_dir()
    if not out_dir.is_absolute():
        out_dir = Path.cwd() / out_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
