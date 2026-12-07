
import os
import time
import shutil

CYAN = "\033[96m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
WHITE = "\033[97m"
PURPLE = "\033[95m"
DIM = "\033[90m"
RESET = "\033[0m"


def rgb(r, g, b):
    return f"\033[38;2;{r};{g};{b}m"


PINK = rgb(255, 105, 180)
GOLD = rgb(255, 190, 70)
LAVENDER = rgb(190, 140, 255)
TURQUOISE = rgb(64, 224, 208)
CORAL = rgb(255, 127, 80)
MINT = rgb(152, 255, 190)


LETTER_SPEED = 0.070

lyrics = [
    (PINK, [
        (2.0, "Jaba ni tamu kuliko soda", 0.075)
    ]),

    (TURQUOISE, [
        (6.5, "Mapenzi ni tamu kuliko jaba", 0.075)
    ]),

    (PINK, [
        (11.0, "Kukosa usingizi ninaogopa", 0.090)
    ]),

    (TURQUOISE, [
        (16.0, "Silali vizuri juu hauko hapa")
    ]),

    (PINK, [
        (18.5, "Ah, ah, ah, ah", 0.080)
    ]),

    (TURQUOISE, [
        (21.0, "Dunia ina watu wengi"),
        (23.5, "na ni wewe natafuta", 0.075)
    ]),

    (PINK, [
        (25.0, "Unanitesa kweli", 0.080),
        (28.0, "kama bei ya mafuta")
    ]),

    (TURQUOISE, [
        (30.0, "Nikipanda juu", 0.090),
        (32.0, "we hushuka chini")
    ]),

    (CORAL, [
        (34.5, "Tutaonana lini?", 0.080)
    ]),

    (YELLOW, [
        (37.0, "I want to love on somebody's daughter")
    ]),

    (PINK, [
        (41.5, "I want to love on somebody's daughter")
    ]),

    (PURPLE, [
        (46.0, "Nataka nikupe penzi,", 0.080),
        (48.5, "tayari niko ready", 0.080)
    ]),

    (BLUE, [
        (51.5, "I wanna love on youuuu,", 0.080),
        (55.0, "Somebody's daughter")
    ])
]


def clear_screen():
    os.system("cls")


def centre_text(text):
    width = shutil.get_terminal_size().columns
    return text.center(width)


def show_header():
    clear_screen()
    print("\n" * 2)
    print(BLUE + "NOW PLAYING" + RESET)
    print(YELLOW + "SOMEBODY'S DAUGHTER" + RESET)
    print(MINT + "YWAYA TAJIRI" + RESET)
    print("\n")


def wait_until(target_time):

    while True:
        remaining = target_time - time.monotonic()

        if remaining <= 0:
            break

        time.sleep(min(remaining, 0.05))


def type_segment(segment, color, speed):

    for character in segment:

        print(
            color + character + RESET,
            end="",
            flush=True
        )

        time.sleep(speed)



def play_lyrics():

    input("3,2,1...")

    start_time = time.monotonic()

    show_header()

    for color, groups in lyrics:

        padding = 0

        for index, item in enumerate(groups):

            if len(item) == 2:
                timestamp, group = item
                speed = LETTER_SPEED

            elif len(item) == 3:
                timestamp, group, speed = item

            else:
                raise ValueError(f"Invalid lyric entry: {item}")

            wait_until(start_time + timestamp)

            if index == 0:
                print(" " * padding, end="", flush=True)

            else:
                print(" ", end="", flush=True)

            type_segment(group, color, speed)

        print()



if __name__ == "__main__":
    play_lyrics()
