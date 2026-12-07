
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

def gradient_text(text, start_color, end_color):

    output = ""

    for i, character in enumerate(text):

        ratio = i / max(len(text) - 1, 1)

        r = int(start_color[0] + (end_color[0] - start_color[0]) * ratio)
        g = int(start_color[1] + (end_color[1] - start_color[1]) * ratio)
        b = int(start_color[2] + (end_color[2] - start_color[2]) * ratio)

        output += rgb(r, g, b) + character

    return output + RESET

SUNSET = (
    "gradient",
    [
        (255, 80, 120),    # Pink
        (255, 150, 70),    # Orange
        (255, 220, 100),   # Gold
        (190, 90, 220),    # Purple
    ],
    0.7
)

OCEAN = (
    "gradient",
    [
        (50, 230, 200),    # Turquoise
        (50, 150, 255),    # Blue
        (140, 100, 255),   # Violet
        (50, 230, 200),    # Back to turquoise
    ],
    0.5
)

ROMANTIC = (
    "gradient",
    [
        (255, 120, 180),   # Rose
        (200, 130, 255),   # Lavender
        (255, 190, 220),   # Light pink
        (255, 120, 180),
    ],
    0.4
)

def interpolate_color(color1, color2, ratio):

    return tuple(
        int(color1[i] + (color2[i] - color1[i]) * ratio)
        for i in range(3)
    )


def get_gradient_color(palette, position):

    colors = palette

    scaled_position = position * (len(colors) - 1)

    index = int(scaled_position)

    ratio = scaled_position - index

    next_index = min(index + 1, len(colors) - 1)

    return interpolate_color(
        colors[index],
        colors[next_index],
        ratio
    )



LETTER_SPEED = 0.070

lyrics = [
    (PINK, [
        (4.0, "I don't know what"),
        (4.1, "I'd do to make you love me")
    ]),

    (TURQUOISE, [
        (8.0, "I swear to God,"),
        (9.0, "I feel so lucky")
        
    ]),

    (PINK, [
        (12.0, "And anytime you're feeling"),
        (12.5, "lonely baby")
    ]),

    (OCEAN, [
        (16.0, "Run like"),
        (17.0, "water to me")
    ]),

    (PINK, [
        (19.5, "I don't know what"),
        (19.6, "I'd do to make you love me")
    ]),

    (TURQUOISE, [
        (24.0, "I swear to God,"),
        (25.0, "I feel so lucky")
    ]),

    (PINK, [
        (28.0, "And anytime you're feeling"),
        (28.5, "lonely baby")
    ]),

    (OCEAN, [
        (32.0, "Run like"),
        (33.0, "water to me")
    ]),

    (CORAL, [
        (36.5, "Nitatuma"),
        (37.0, "njiwaaa,"),
        (40.0, "aje"),
        (41.0, "kukuelezaaa")
    ]),

    (YELLOW,[
        (44.5, "Vile"),
        (45.0, "nakupendaaaaa,"),
        (48.0, "siachi"),
        (49.0, "kukuwazaaaaa")
    ]),

    (PURPLE, [
        (52.0, "And if I"),
        (53.0, "everrrrrrr,"),
        (55.5, "if I ever let you down")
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
    print(BLUE + ("NOW PLAYING") + RESET)
    print(YELLOW + ("RUN LIKE WATER") + RESET)
    print(MINT + ("BIEN") + RESET)
    print("\n")


def wait_until(target_time):
    while True:
        remaining = target_time - time.monotonic()

        if remaining <= 0:
            break

        time.sleep(min(remaining, 0.05))


def type_segment(segment, color):

    # Check whether this is a gradient
    if isinstance(color, tuple) and color[0] == "gradient":

        palette = color[1]
        speed = color[2]

        start_time = time.monotonic()

        for index, character in enumerate(segment):

            elapsed = time.monotonic() - start_time

            position = (
                index / max(len(segment) - 1, 1)
                + elapsed * speed
            ) % 1

            current_color = get_gradient_color(
                palette,
                position
            )

            print(
                rgb(*current_color) + character + RESET,
                end="",
                flush=True
            )

            time.sleep(LETTER_SPEED)

    else:

        # Ordinary solid colour
        for character in segment:

            print(
                color + character + RESET,
                end="",
                flush=True
            )

            time.sleep(LETTER_SPEED)


def play_lyrics():

    input("3,2,1...")

    start_time = time.monotonic()

    show_header()

    for color, groups in lyrics:

        # Fixed left position
        padding = 0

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
