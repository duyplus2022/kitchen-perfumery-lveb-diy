import os

# Fragrance oils/accords for the public notes, in grams.
# Whole grams so a beginner can weigh each one on a 1g kitchen scale.
TOP = [("blackcurrant", 2.0), ("pear", 2.0)]
HEART = [("iris", 3.0), ("jasmine", 2.0), ("orange blossom", 2.0)]
BASE = [
    ("praline", 3.0),
    ("vanilla", 3.0),
    ("tonka bean", 2.0),
    ("patchouli", 1.0),
]
ALCOHOL_G = 80.0

REQUIRED_NOTES = [
    "blackcurrant",
    "pear",
    "iris",
    "jasmine",
    "orange blossom",
    "praline",
    "vanilla",
    "tonka bean",
    "patchouli",
]


def line(label, items):
    parts = ", ".join(f"{name} {grams:.1f}g" for name, grams in items)
    return f"{label}: {parts}."


def build_entry():
    fragrance_g = sum(g for _, g in TOP + HEART + BASE)
    total_g = fragrance_g + ALCOHOL_G
    assert abs(total_g - 100.0) < 1e-9, total_g

    lines = [
        "Kitchen Perfume Inspired by La Vie Est Belle (100.0g)",
        "An original DIY blend from its public notes only, not the proprietary formula.",
        "Use a fragrance oil for each note; weigh on a 1g kitchen scale.",
        line("Top", TOP),
        line("Heart", HEART),
        line("Base", BASE),
        f"Perfumer's alcohol {ALCOHOL_G:.1f}g. Total {total_g:.1f}g.",
        "Mix: 1) Weigh base, heart, then top into a clean glass bottle. "
        "2) Add the alcohol and swirl gently until clear. "
        "3) Cap tightly and label with the date.",
        "Macerate: rest 14 days in a dark cupboard, swirling once a day; "
        "rest 2 more days before first wear.",
        "Patch-test: dab one drop on your inner elbow, wait 24 hours, "
        "and do not wear it if redness or itching appears.",
    ]
    text = "\n".join(lines)

    # Every amount must be weighable on a 1g kitchen scale.
    for _name, grams in TOP + HEART + BASE:
        assert grams >= 1.0, grams
    assert ALCOHOL_G >= 1.0

    lowered = text.lower()
    for note in REQUIRED_NOTES:
        assert note in lowered, note
    assert 1 <= len(text) <= 800, len(text)
    assert text.strip(), "entry must not be blank"
    # The patch-test safety note closes the recipe, with nothing after it.
    assert lines[-1].startswith("Patch-test:"), lines[-1]
    assert "24 hours" in lines[-1]
    return text


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = build_entry()
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
