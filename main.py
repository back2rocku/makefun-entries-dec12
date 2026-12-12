"""Last-words printer for a laptop dying at one percent."""

# The fan is screaming its final chorus; make it count.
FINAL_WHIR = "Tell my fan I loved her. Also, your passwords are in a folder called 'definitely not passwords'."


def whisper_the_last_line():
    try:
        screen = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        screen = open('output/entry.txt', 'w', encoding='utf-8')
    with screen:
        screen.write(FINAL_WHIR)
    print(FINAL_WHIR)


whisper_the_last_line()
