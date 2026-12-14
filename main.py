"""Lock the Character, Lock the Look (1,000 characters max).

Craft notes: character-consistency research says the fix is a
workflow, not a magic prompt — a locked reference sheet, an identity
anchor paragraph pasted verbatim into every shot (never paraphrased,
never chained from the previous shot's output), keyframe-first
approval, lip-sync as a separate pass after motion, and a QC loop
that re-derives from the sheet when drift appears. The formula packs
that into numbered, checkable steps with defaults (seed, fps, export)
inside the 1,000-character cap, using an original character (Pip).
Deterministic text.
"""
import os

# Revision pass: compressed to 969 of 1,000 characters by cutting
# tool names — the formula must survive whichever generator the
# creator owns. What could not be cut: verbatim anchor, reference
# the sheet never the last shot, keyframe before motion, lip-sync
# as its own pass. Those four rules are where consistency is won;
# everything else is defaults a creator can tune.
ENTRY = (
    "LOCK-THE-LOOK FORMULA (original character: Pip). "
    "1) SHEET: generate one reference sheet — front, 3/4 L/R, profile, "
    "back, 3 expressions — same light; freeze as pip-v1, never edit. "
    "2) ANCHOR (paste verbatim every shot): 'Pip, 8, round face, "
    "copper bob, green eyes, mustard raincoat, red boots, brass key "
    "necklace, 3-head proportions, flat 2D storybook style.' "
    "3) SHOT TEMPLATE: [anchor] + [action] + [camera: locked medium] "
    "+ [light] + [set] + negative: 'no new outfit, no extra fingers, "
    "no text'. Always reference pip-v1, never the last shot. "
    "4) KEYFRAME FIRST: approve a still per shot, then animate it; "
    "fixed seed, 24fps, same aspect all scene; last frame seeds next. "
    "5) VOICE: one cloned voice profile; record dialogue first, "
    "lip-sync as separate pass on close-ups only; ambience -18dB "
    "under dialogue, music ducked. "
    "6) QC: overlay sheet vs frame; if hair/coat/key drift, "
    "regenerate from sheet, not by patching. Export 1080x1920, "
    "upscale last, deflicker before encode."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
