"""A dog's Yelp review of its human, filed from floor level."""

# The reviewer has four legs, strong opinions, and a favourite rug corner.
YELP_VERDICT = "★★☆☆☆ Great floors for napping, but the man throws my ball, then acts surprised I want it thrown again; also he eats the good cheese standing up, like a raccoon with a mortgage."


def file_the_review():
    try:
        dish = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        dish = open('output/entry.txt', 'w', encoding='utf-8')
    with dish:
        dish.write(YELP_VERDICT)
    print(YELP_VERDICT)


file_the_review()
