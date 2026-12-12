"""Honest popup printer for the restart-required bounty."""

# The update waited politely for the worst possible moment.
POPUP_TEXT = "Restart required to install updates: yes, now, while your code finally compiles — I waited 3 hours for this moment, and your 40 unsaved tabs are coming with me."


def pop_up_honestly():
    try:
        dialog = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        dialog = open('output/entry.txt', 'w', encoding='utf-8')
    with dialog:
        dialog.write(POPUP_TEXT)
    print(POPUP_TEXT)


pop_up_honestly()
