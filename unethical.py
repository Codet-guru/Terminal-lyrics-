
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
    (LAVENDER, [
        (0.5, "I don't know what it is")
    ]),

    (LAVENDER, [
        (3.0, "Got me wrapped around your cold fingertips")
    ]),

    (LAVENDER, [
        (7.0, "Maybe it's my fault I can't walk away")
    ]),

    (LAVENDER, [
        (10.5, "Maybe I just started feeling a little shame")
    ]),

    (LAVENDER, [
        (14.5, "Oh, I've been"),
        (15.0, "waiting for the sunset")
    ]),

    (LAVENDER, [
        (17.5, "Waiting on a sorry")
    ]),

    (LAVENDER, [
        (19.0, "But you're never sorry"), 
        (21.0, "are you?")
    ]),

    (LAVENDER, [
        (23.0, "No,"),
        (23.5, "you don't even care")
    ]),

    (LAVENDER, [
        (24.0, "How can you stand to"),
        (25.0, "watch"),
        (28.0, "while I'm")
    ]),

    (LAVENDER, [
        (30.0, "Breaking all my bones,"),
        (32.0, "tryin' to hold you close")
        
    ]),

    (LAVENDER, [
        (33.0, "Cut my heart right out of my body")
    ]),

    (LAVENDER, [
        (37.0, "Tearing off my skin,"),
        (39.0, "just to let you in")
    ]),

    (LAVENDER, [
        (40.5, "Isn't it a bit", 0.075),
        (42.0,"unethical?", 0.085)
    ]),

    (LAVENDER, [
        (44.0, "Got me on my knees,"), 
        (46.0, "have you any mercy?")
    ]),

    (LAVENDER,[
        (48.0, "Every time you hurt me,"),
        (49.0, "baby", 0.080)
    ]),

    (LAVENDER, [
        (51.0, "Tell me, have I not"), 
        (53.0, "given you enough?")
    ]),

    (LAVENDER, [
        (55.0, "If you ever loved me", 0.080),
        (56.0, "let me go", 0.080)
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

    print(WHITE + "NOW PLAYING" + RESET)
    print(RED + "UNETHICAL" + RESET)
    print(GOLD + "FAOUZIA" + RESET)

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
