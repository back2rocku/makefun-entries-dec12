"""Confession printer for the works-on-my-machine excuse bounty."""

# Production broke; the laptop remains smugly green.
ALIBI_LINE = "It works on my machine — mine still has the undocumented FEATURE_X=banana env var from March, and yours died at 09:41 in front of the client because prod reads that variable as a timezone."


def confess_the_difference():
    try:
        logbook = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        logbook = open('output/entry.txt', 'w', encoding='utf-8')
    with logbook:
        logbook.write(ALIBI_LINE)
    print(ALIBI_LINE)


confess_the_difference()
