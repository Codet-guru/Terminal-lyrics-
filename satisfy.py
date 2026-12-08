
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


LETTER_SPEED = 0.060

lyrics = [
    (BLUE, [
        (1.5, "Come upendwe na bidii")
    ]),

    (BLUE, [
        (3.0, "Version yako ya jana idie")
    ]),

    (BLUE, [
        (5.0, "Naseti mood kusahau"),
        (7.0, "hauwezi")
    ]),

    (BLUE, [
        (8.0, "No lie no lie,"),
        (9.5, "I'm on a high")
    ]),

    (BLUE, [
        (10.5, "Sweetness I desire"),
        (12.7, "satisfier")
    ]),

    (PINK, [
        (14.2, "They see me moving")
    ]),

    (PINK, [
        (15.0, "They can recognize")
    ]),

    (PINK, [
        (17.0, "Vile hiyo version yangu ya jana imedie ie ie")
    ]),

    (PINK, [
        (20.0, "My oh  my,"),
        (21.0, "I'm on a high")
    ]),

    (PINK, [
        (22.5, "Deep like my desire,")
        
    ]),

    (BLUE, [
        (24.0, "Satisfierrrr")
    ]),

    (PINK, [
        (26.0, "I only wanna show you good things")
    ]),

    (PINK, [
        (28.0, "Ukiwa kwa giza,"),
        (29.5, "ni mi waitaaaaa", 0.070)
    ]),

    (PINK, [
        (32.0, "Sina noma wakiongea na we")
    ]),

    (PINK, [
        (34.0, "Sina noma wakiongea na we")
    ]),

    (PINK,[
        (36.0, "Oh baby my baby")
    ]),

    (PINK, [
        (38.0, "Only want the finer things", 0.070)
    ]),

    (PINK, [
        (40.0, "You're taking your time when", 0.055)
    ]),

    (PINK, [
        (41.0, "I'm losing my mind but ah")
    ]),

    (PINK, [
        (43.0, "Sina noma wakiongea na we")
    ]),

    (PINK, [
        (45.5, "Sina noma wakiongea na we")
    ]),

    (PINK, [
        (48.0, "I,", 0.075),
        (49.0, "nakudai,", 0.075),
       (50.0, "if you like", 0.080)
    ]),

    (PINK, [
        (52.0, "I can make you testify", 0.080)
    ]),

    (PINK, [
        (55.0, "Surrender vile napenda, vile napenda", 0.080)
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

    print(CYAN + "NOW PLAYING" + RESET)
    print(LAVENDER + "SATISFY" + RESET)
    print(CORAL + "NJERAE x NYASHINSKI" + RESET)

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

    terminal_width = shutil.get_terminal_size().columns

    for color, groups in lyrics:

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
                print("", end="", flush=True)

            else:
                print(" ", end="", flush=True)

            type_segment(group, color, speed)

        print()



if __name__ == "__main__":
    play_lyrics()
