"""One-line luxury recipe printer for the 3-ingredient bounty."""

# Three cheap ingredients, one expensive illusion, zero garnish theatre.
PANTRY_LINE = "Eggs, butter, and chives: soft-scramble the eggs low and slow, fold in butter browned to hazelnut off the heat, shower chives — a $28 hotel breakfast for pocket change."


def plate_the_recipe():
    try:
        skillet = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        skillet = open('output/entry.txt', 'w', encoding='utf-8')
    with skillet:
        skillet.write(PANTRY_LINE)
    print(PANTRY_LINE)


plate_the_recipe()
