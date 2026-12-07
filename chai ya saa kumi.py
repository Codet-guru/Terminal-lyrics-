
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

LETTER_SPEED = 0.090

lyrics = [
    (WHITE, [
        (3.0, "Moyo wangu ina viraka,"),
        (6.0, "juu wengi walinimess")
        
    ]),

    (CYAN, [
        (9.0, "Ila tangu kukupata,"),
        (11.8, "I swear naskia best")
        
    ]),

    (PURPLE, [
        (15.0, "Na wakitukazia,"),
        (18.0, "njoo turuke fence")
    ]),

    (WHITE, [
        (20.0, "Penzi letu telemundo,"),
        (23.0, "nobody can contest")
    ]),

    (CYAN, [
        (25.7, "Kidogo ukinigusa,"),
        (28.5, "mwilini napata goosebumps")
    ]),

    (WHITE, [
        (32.0, "When I am with you ni ukweli tu")

    ]),

    (YELLOW, [
        (35.0, "I'll do anything"),
        (36.0, "for love")
    ]),

    (PURPLE, [
        (37.0, "Ni mpole tena msupa,"),
        (40.0, "mwoneni figa ya chupa")
    ]),

    (YELLOW, [
        (43.0, "Nikiwa naye mnisamehe,"),
        (45.0, "I'll do anything for love")
    ]),

    (CYAN, [
        (47.0, "Nakungoja"),
        (49.0, "kuliko"),
        (50.0, "chai ya"),
        (51.0, "saa kumi")
    ]),

    (WHITE,[
        (53.0, "Usiku"),
        (54.0, "mchana"),
        (56.0, "ni wewe tu ndio nawaza")
    ]),

    (PURPLE, [
        (59.0, "My subira"),
        (61.0, "wantuliza"),
        (63.0, "vizuri")
    ]),

    (CYAN, [
        (65.0, "Nangoja fursa"),
        (67.0, "nikupeleke kwa"),
        (69.0, "mama.")
    ])
]


def clear_screen():
    os.system("cls")


def centre_text(text):
    width = shutil.get_terminal_size().columns
    return text.center(width)


def show_header():
    clear_screen()
    print("\n" * 4)
    print(CYAN + centre_text("NOW PLAYING") + RESET)
    print(WHITE + centre_text("CHAI YA SAA KUMI") + RESET)
    print(YELLOW + centre_text("YWAYA TAJIRI") + RESET)
    print("\n")


def wait_until(target_time):
    while True:
        remaining = target_time - time.monotonic()

        if remaining <= 0:
            break

        time.sleep(min(remaining, 0.05))


def type_segment(segment, color):
    for character in segment:
        print(color + character + RESET, end="", flush=True)
        time.sleep(LETTER_SPEED)


def play_lyrics():

    input("Press ENTER when the song starts...")

    start_time = time.monotonic()

    show_header()

    for color, groups in lyrics:

        # Calculate the complete line for centering
        full_line = " ".join(group for timestamp, group in groups)

        width = shutil.get_terminal_size().columns
        padding = max(0, (width - len(full_line)) // 2)

        for index, (timestamp, group) in enumerate(groups):

            wait_until(start_time + timestamp)

            # Position the beginning of the lyric line
            if index == 0:
                print(" " * padding, end="", flush=True)

            # Separate groups without breaking the line
            else:
                print(" ", end="", flush=True)

            type_segment(group, color)

        # Move to a new line only after the complete lyric line
        print()


if __name__ == "__main__":
    play_lyrics()
