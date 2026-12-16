import os

ENTRY = """Mahogany Teakwood-inspired DIY candle - original blend from public notes only, not the proprietary formula.
One 75mm jar, 194.4g fill: frosted lavender is the cool top, rich mahogany and black teakwood the woody heart, dark oak the dry base.
Weigh soy wax 180g; fragrance oils 14.4g (8% load on wax): rich mahogany 5.0g, black teakwood 4.4g, dark oak 3.0g, frosted lavender 2.0g (sum 14.4g; 180+14.4=194.4g). Wick: one pre-tabbed CD-14 cotton wick, 1.2g.
1) Center the wick in a clean, dry jar; warm the jar. Melt wax in a double boiler to 75°C, stirring; never direct heat.
2) Off heat, cool to 65°C. Add fragrance, stir slowly 2 minutes, scraping the sides so it binds.
3) At 55-60°C pour slowly down the jar side; hold the wick centered with a clothespin across the rim; tap out bubbles.
4) Cool undisturbed 24 hours, lid, and cure 10 days before the first burn.
Safety: trim the wick to 5mm before each burn, burn at most 4 hours on a heatproof surface, and never leave a lit candle unattended."""

WAX_GRAMS = 180.0
FRAGRANCE_GRAMS = [5.0, 4.4, 3.0, 2.0]  # mahogany, teakwood, oak, lavender
WICK_GRAMS = 1.2


def main():
    assert ENTRY.strip() and ENTRY == ENTRY.strip()
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    fragrance_total = sum(FRAGRANCE_GRAMS)
    assert abs(fragrance_total - 14.4) < 1e-9
    assert abs(fragrance_total / WAX_GRAMS - 0.08) < 1e-9
    assert abs(WAX_GRAMS + fragrance_total - 194.4) < 1e-9
    assert WICK_GRAMS > 0
    # fragrance load stays in the safe 6-10% band for soy wax
    assert 0.06 <= fragrance_total / WAX_GRAMS <= 0.10
    # jar fill: wax + fragrance, wick tab sits below the pour line
    assert WAX_GRAMS + fragrance_total + WICK_GRAMS < 200.0
    for phrase in (
        "rich mahogany",
        "black teakwood",
        "dark oak",
        "frosted lavender",
        "not the proprietary formula",
        "180g",
        "14.4g",
        "CD-14",
        "75°C",
        "65°C",
        "55-60°C",
        "cure 10 days",
        "Safety:",
        "never leave a lit candle unattended",
    ):
        assert phrase in ENTRY, phrase
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    main()
