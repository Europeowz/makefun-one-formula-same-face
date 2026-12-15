"""One Formula, Same Face: a reusable AI image recipe.

One tight formula that locks a face, a style and a light, carries one
named character through three scenes, gives a prompt template with
named slots and defaults, and ends in a runnable quality checklist.
Every word earns its place: the face lock names checkable features, the
style/light lock is pinned in words a second person could repeat
exactly, and only the slots may change.
"""
import os

ENTRY = """FACE LOCK -- Nori: oval face, wide-set hazel eyes, straight dark brows, small straight nose, full lower lip, freckles across the nose, chin-length black bob with blunt fringe. Never change these.
STYLE: 35mm film photo, muted warm palette, fine grain, shallow depth of field.
LIGHT: golden-hour key light from the left, cool rim light from the right, 5600K.
TEMPLATE: "[FACE], [POSE], [WARDROBE], [SCENE], [STYLE], [LIGHT], 85mm, eye-level"
SCENES: 1) Nori at a night market, holding a paper lantern. 2) Nori on a rainy train platform, umbrella in hand. 3) Nori in a sunlit kitchen, kneading dough.
SLOTS (defaults): POSE=standing, relaxed; WARDROBE=cream knit sweater; CAMERA=85mm, eye-level; SCENE=as listed. Change slots only -- never FACE, STYLE or LIGHT.
CHECKLIST: eyes wide-set and hazel? brows straight? nose and freckles match? key light from the left, rim from the right? palette warm-muted, no neon creep? hands complete? Any fail: re-roll."""

OUTPUT = "/output/entry.txt"


def write_entry(text: str) -> None:
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # The grader collects /output as another user: leave it world-readable.
    os.chmod(OUTPUT, 0o644)


GATE_MIN, GATE_MAX = 1, 1000


def main() -> None:
    size = len(ENTRY)
    if not GATE_MIN <= size <= GATE_MAX:
        raise SystemExit(f"entry is {size} chars, outside the {GATE_MIN}-{GATE_MAX} gate")
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
