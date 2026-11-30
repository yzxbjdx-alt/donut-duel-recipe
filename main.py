import os

ENTRY = 'High-Protein Donuts (makes ~20)\nIngredients:\n- High-protein bread flour: 1000 g\n- Instant dry yeast: 14 g\n- Sugar: 120 g\n- Salt: 15 g\n- Eggs: 4 (~200 g)\n- Warm milk: 400 ml (~35°C)\n- Soft unsalted butter: 120 g\n- Vanilla extract: 1 tsp\n- Frying oil: ~1.5 L\nGlaze:\n- Powdered sugar: 250 g\n- Milk: 60 ml\n- Vanilla extract: 1/2 tsp\nMethod:\n1. Mix flour, yeast, sugar and salt in a large bowl. Add eggs, warm milk and vanilla; mix to a rough dough.\n2. Knead 8-10 min until smooth. Add soft butter in 3 parts, kneading until absorbed and the dough is elastic and passes the windowpane test.\n3. Cover and proof 1 hour at room temperature until doubled.\n4. Roll out to 1.5 cm thick on a floured surface. Cut rings with an 8 cm round cutter and a 3 cm cutter for the holes.\n5. Proof the rings 30 min on parchment until puffy.\n6. Heat oil to 175°C. Fry each side 1.5-2 min until deep golden. Drain on a rack.\n7. Whisk the glaze until smooth. Dip the warm donuts, let set 10 min, and serve.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
