#!/usr/bin/env python3
"""Lock the Character, Lock the Look.

A dense, reusable AI-video formula in exactly 1,000 characters:
character sheet for Milo, verbatim identity anchors, a shot
template, continuity rules, one locked voice, and a finish pass.
Every section is a checkable default, not general advice, so a
first-time creator can run it end to end and keep Milo on model.
"""

import os

FORMULA = """LOCK THE CHARACTER, LOCK THE LOOK
1 SHEET: Milo,9: round face, copper bob, teal hoodie, mustard scarf, freckles, amber eyes, 3-head tall. Front/side/back/3-4, 6 faces, 4 poses = ref_milo.png.
2 ANCHORS, paste verbatim, never reword: "Milo, round face, copper bob, teal hoodie, mustard scarf, freckles, amber eyes, flat 2D storybook, thick outline, #F2A65A/#1F7A8C/#F4E1C1".
3 SHOT: [ANCHORS]+[action]+[place/props]+[35mm eye-level push-in]+[golden light]. Neg: extra fingers, morph, outfit change, text.
4 CONTINUITY: same seed family; ref/LoRA (.7) per shot; wardrobe+props locked; last frame N = first frame N+1; keep direction+eyeline; regen colour shifts.
5 VOICE: one cloned profile, pitch+2, 150wpm. Record lines first, cut to beats, lip-sync; room tone -30dB, music -12dB under speech, SFX on action.
6 FINISH: upscale 2x, 24fps, deflicker, inpaint hands/eyes, warm grade, 1080x1920, -14 LUFS.
FIX: face drifts>raise ref; outfit swaps>restate anchors; flicker>lower motion; lips>shorter lines."""


def main() -> None:
    assert len(FORMULA) == 1000, f"formula is {len(FORMULA)} chars, want 1000"
    for section in ("SHEET", "ANCHORS", "SHOT", "CONTINUITY",
                    "VOICE", "FINISH", "FIX"):
        assert section in FORMULA, f"missing section: {section}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(FORMULA)


if __name__ == "__main__":
    main()
