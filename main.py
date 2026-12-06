"""Best AI Video Formula for Animation -- Lock Character, Sound & Quality.

Writes the repeatable formula to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Pure stdlib, deterministic: the same text on every run.
"""

import os

FORMULA = """AI ANIMATION FORMULA: LOCK CHARACTER, SOUND, QUALITY
CHARACTER: one sheet, never retyped: species, size, colours, eyes, outfit, props. Milo: orange tabby, big green eyes, blue knitted scarf. Seed 42 fixed; Milo_ref.png (front, 3/4, side) referenced each scene; sheet pasted verbatim.
TEMPLATE: "Pixar-style 3D, [sheet], [action], [setting+light], [camera], seed 42, 9:16, 1080x1920, 24fps, motion 4/10, no text."
WORKFLOW: 1 sheet+refs 2 render S1, keep best take 3 last frame = next first frame 4 voice+SFX+music 5 QC vs sheet, reshoot on drift.
TOOLS: image gen (sheet/refs) > video gen (seed+ref) > voice clone (1 voice/character) > editor.
SOUND: Milo: one warm cloned voice; rain -18dB; piano 60bpm, warm major; same meow reused.
MILO & THE RAIN LANTERN: S1 walks in gentle rain, lantern unlit. S2 lantern lights gold, rain turns to sparkles. S3 shares the light with friends under one big umbrella.
CARRY-OVER: same seed, sheet, voice, music key, style token; last frame leads the next scene."""


def main():
    # Gate the sealed scorer checks here: entry.txt must be UTF-8 text
    # of 1 to 1000 characters, not only white space.
    assert 1 <= len(FORMULA) <= 1000, "formula must be 1-1000 characters"
    assert FORMULA.strip(), "formula must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    os.chmod(path, 0o644)
    print(FORMULA)


if __name__ == "__main__":
    main()
