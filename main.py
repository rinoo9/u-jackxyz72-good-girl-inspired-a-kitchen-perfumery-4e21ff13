import os

ENTRY = (
    "Split-Pour Stiletto: Good Girl-inspired perfume, 30 g at 20%. Twist: rest bright and warm "
    "accords apart 48 hours, then marry them so coffee stays awake over vanilla.\n"
    "Bright accord: almond 0.6 g, coffee 0.9 g, tuberose 1.2 g, jasmine sambac 1.0 g. "
    "Warm accord: tonka bean 0.8 g, cacao 0.7 g, vanilla 0.8 g. "
    "Carrier: 24.0 g perfumer's alcohol (190-proof ethanol). Concentrate totals 6.0 g.\n"
    "Steps: weigh each accord into a clean glass vial (0.01 g scale), add 6 g alcohol each, cap, "
    "shake 30 seconds. Rest 48 hours dark, shaking daily. Pour both into a 30 ml amber spray "
    "bottle, add last 12 g alcohol, cap, roll gently. Label date + contents.\n"
    "Cure 14 days dark. Sniff on paper day 7 and 14: almond-coffee opens, tuberose-jasmine blooms, "
    "tonka-cacao-vanilla lingers. Coffee loud? Cure 7 more days.\n"
    "Safety: patch-test one spray inside the elbow, wait 24 hours; stop if it itches or reddens. "
    "Flammable: keep from flame, heat, children. Never ingest; avoid eyes and broken skin. "
    "Inspired-by only, not the original."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
