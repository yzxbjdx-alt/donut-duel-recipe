from pathlib import Path

LINES = [
    "High-Protein Donuts (makes ~20)",
    "Ingredients:",
    "- High-protein bread flour: 1000 g",
    "- Instant dry yeast: 14 g",
    "- Sugar: 120 g",
    "- Salt: 15 g",
    "- Eggs: 4 (~200 g)",
    "- Warm milk: 400 ml (~35°C)",
    "- Soft unsalted butter: 120 g",
    "- Vanilla extract: 1 tsp",
    "- Frying oil: ~1.5 L",
    "Glaze:",
    "- Powdered sugar: 250 g",
    "- Milk: 60 ml",
    "- Vanilla extract: 1/2 tsp",
    "Method:",
    "1. Mix flour, yeast, sugar and salt in a large bowl. Add eggs, warm milk and vanilla; mix to a rough dough.",
    "2. Knead 8-10 min until smooth. Add soft butter in 3 parts, kneading until absorbed and the dough is elastic and passes the windowpane test.",
    "3. Cover and proof 1 hour at room temperature until doubled.",
    "4. Roll out to 1.5 cm thick on a floured surface. Cut rings with an 8 cm round cutter and a 3 cm cutter for the holes.",
    "5. Proof the rings 30 min on parchment until puffy.",
    "6. Heat oil to 175°C. Fry each side 1.5-2 min until deep golden. Drain on a rack.",
    "7. Whisk the glaze until smooth. Dip the warm donuts, let set 10 min, and serve.",
]
ENTRY = "\n".join(LINES)


def main():
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
