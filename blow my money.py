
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


LETTER_SPEED = 0.045

lyrics = [
    (BLUE, [
        (1.0, "For real man, y'all already know", 0.042)
    ]),

    (BLUE, [
        (3.0, "Ati, I remember those days wakisema hii ni phase", 0.042)
    ]),

    (BLUE, [
        (6.0, "Saa hizi tuko thirty two bado sisi tunablaze", 0.040)
    ]),

    (BLUE, [
        (8.0, "Nina amkanga 4:20 nakiwasha nikitense")
    ]),

    (BLUE, [
        (11.0, "Nikidhani niko ghetto kumbe maisha ilishachange", 0.040)
    ]),

    (BLUE, [
        (14.0, "Naeza sink naeza float inadepend")
    ]),

    (BLUE, [
        (16.0, "Mama alinifunza kusave mi namfunza kuspend")
    ]),

    (BLUE, [
        (18.0, "I come from the strong ends")
    ]),

    (BLUE, [
        (19.5, "Huku hakuna weak ends")
    ]),

    (BLUE, [
        (21.0, "Scar you have a big head", 0.035)
    ]),

    (BLUE, [
        (22.5, "THAT'S WHAT SHE SAIDDDDD...")
    ]),
]


def clear_screen():
    os.system("cls")


def centre_text(text):
    width = shutil.get_terminal_size().columns
    return text.center(width)


def show_header():
    clear_screen()
    print("\n" * 2)

    print(WHITE + centre_text(" NOW PLAYING ") + RESET)
    print(YELLOW + centre_text(" 'BLOW DELUXE' ") + RESET)
    print(CORAL + centre_text("SCAR MKADINALI") + RESET)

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
                padding = max(0, (terminal_width - len(group)) // 2)
                print(" " * padding, end="", flush=True)

            else:
                print(" ", end="", flush=True)

            type_segment(group, color, speed)

        print()



if __name__ == "__main__":
    play_lyrics()
