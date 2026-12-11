from pathlib import Path

RECIPE = """SAUVAGE-INSPIRED DIY EAU DE PARFUM (30 ml, 20% EDP)
Dilution: 6.0ml concentrate (120 drops) + 24.0ml 96% perfumer's ethanol (SDA 40B); 1:4 ratio.
INGREDIENTS (20 drops = 1ml):
Top (35%, 42d/2.1ml): Calabrian Bergamot FCF EO 42d (2.1ml).
Heart (15%, 18d/0.9ml): French Lavender EO 10d (0.5ml), Sichuan Pepper CO2 6d (0.3ml), Star Anise EO 2d (0.1ml).
Base (50%, 60d/3.0ml): Ambroxan (10% ethanol) 54d (2.7ml), Vanilla abs. (10%) 6d (0.3ml).
MIXING: In clean 30ml amber glass, add Base, swirl; add Heart, swirl; add Top. Swirl 30s, slowly add ethanol, cap tightly.
MACERATION: 28 days in darkness at 16-18C (61-64F). Days 1-2: undisturbed. Days 3, 6, 9, 12, 15: gently invert 3x (no vigorous shaking). Days 21 & 28: gentle swirl; cold-filter if cloudy.
SAFETY: Flammable (~13C flashpoint): no flames/sparks. Use ventilation and nitrile gloves. FCF bergamot is non-phototoxic; avoid eyes/broken skin, 48h inner-arm patch test. Store upright, sealed, away from heat/light/children."""


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    if not (1 <= len(RECIPE) <= 1000):
        raise ValueError(f"Recipe length {len(RECIPE)} out of 1-1000 range")
    output_file.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
