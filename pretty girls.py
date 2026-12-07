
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


LETTER_SPEED = 0.050

lyrics = [
    (BLUE, [
        (0.8, "Yes yes to all the pretty gal dem", 0.060)
    ]),

    (BLUE, [
        (4.0, "Wey love to dance and flex yes", 0.055)
    ]),

    (BLUE, [
        (6.0, "Wey no dey to like stress", 0.055),
        (8.0, "mmh", 0.055)
    ]),

    (BLUE, [
        (10.0, "A pretty gal called Jennifer")
    ]),

    (BLUE, [
        (12.0, "She dey do what she want")
    ]),

    (BLUE, [
        (13.0, "She no dey send no man no wah", 0.048)
    ]),

    (BLUE, [
        (15.0, "She got the wickedest smile and her body on soft", 0.045),
        (18.0, "ouuu", 0.048)
    ]),

    (BLUE, [
        (19.0, "Do her thing on her own"),
        (20.0, "She no need nobody ooo")
    ]),

    (BLUE, [
        (22.0, "She dey killy me slow ma lo pami ooo")
    ]),

    (BLUE, [
        (24.5, "Omoge mi no stop make you run am dey go"),
        (28.0, "aaah", 0.055)
    ]),

    (BLUE, [
        (30.0, "She wan party", 0.058),
        (30.5, "eh", 0.058),
        (31.0, "Shey Lavida wanna party eh", 0.058)
    ]),

    (PINK, [
        (33.0, "If you wan come run don't walk ye")
    ]),

    (PINK, [
        (36.0, "Omo party we party all the time yeeh")
    ]),

    (PINK, [
        (39.0, "She wan party", 0.058),
        (39.5, "eh", 0.058),
        (40.5, "Shey Lavida wanna party eh", 0.058)
    ]),

    (PINK,[
        (43.0, "If you wan come run don't walk ye")
    ]),

    (PINK, [
        (46.0, "Omo party we party all the time yeeh")
    ]),

    (PINK, [
        (48.0, "Yes, yes", 0.055),
        (49.0, "to all the pretty gal", 0.055),
        (51.0, "dem", 0.055)
    ]),

    (PINK,[
        (52.0,"Wey love to dance and flex", 0.055),
        (53.0, "yes", 0.055)
    ]),

    (PINK, [
        (54.0, "Wey no dey to like stress", 0.055),
        (56.0, "mmh", 0.055)
    ]), 

    (PINK, [
        (57.0, "Again again,", 0.055),
        (58.0, "yes, yes", 0.055)
    ]),

    (PINK, [
        (59.0, "To all the pretty gal"),
        (60.0, "dem", 0.055)
    ]),

    (PINK, [
        (61.0, "Wey love to dance and flex"),
        (63.0, "yes", 0.055)
    ]),

    (PINK, [
        (64.0, "Wey no dey to like stress", 0.055),
        (66.0, "eeh", 0.052)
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

    print(WHITE + "NOW PLAYING" + RESET)
    print(YELLOW + "PRETTY GIRLS" + RESET)
    print(CORAL + "JOEBOY" + RESET)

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
