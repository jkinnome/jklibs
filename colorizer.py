"""
COLORIZER
PART OF JK'S CUSTOM LIBRARIES

This library exists to make it simple to add colors and styles to your terminal.

Created by JK
Copyright 2026
"""

import re as _re


class Color:
    def __init__(self, name: str, color: str) -> None:
        self.name = name
        self.color = color

    @property
    def literal(self) -> str:
        return self.color.replace("\033", "\\033")

    def __add__(self, other):
        if not isinstance(other, Color):
            raise TypeError(f"Cannot combine Color with {type(other).__name__}")
        return Color(f"{self.name}+{other.name}", self.color + other.color)

    def __repr__(self) -> str:
        return f"This is the {self.name} Color object. The color ansi escape code is {self.literal}."

    def __str__(self) -> str:
        return self.color


RED = Color("Red", "\033[31m")
GREEN = Color("Green", "\033[32m")
YELLOW = Color("Yellow", "\033[33m")
BLUE = Color("Blue", "\033[34m")
CYAN = Color("Cyan", "\033[36m")
WHITE = Color("White", "\033[37m")
BLACK = Color("Black", "\033[30m")
MAGENTA = Color("Magenta", "\033[35m")
GOLD = Color("Gold", "\033[38;2;212;175;55m")

B_BLACK = Color("Bright Black", "\033[90m")
B_RED = Color("Bright Red", "\033[91m")
B_GREEN = Color("Bright Green", "\033[92m")
B_YELLOW = Color("Bright Yellow", "\033[93m")
B_BLUE = Color("Bright Blue", "\033[94m")
B_MAGENTA = Color("Bright Magenta", "\033[95m")
B_CYAN = Color("Bright Cyan", "\033[96m")
B_WHITE = Color("Bright White", "\033[97m")
# TEXT STYLING
BOLD = Color("Bold", "\033[1m")
UNDERLINE = Color("Underline", "\033[4m")
STRIKETHROUGH = Color("Strikethrough", "\033[9m")
ITALIC = Color("Italic", "\033[3m")
REVERSE = Color("Reverse", "\033[7m")
# RESET
RESET = Color("RESET", "\033[0m")

# without black, because black is invisible in most terminals
custom_colors: list[Color] = [RED, GREEN, YELLOW, BLUE, CYAN, WHITE, MAGENTA, B_RED, B_BLACK, B_BLUE, B_CYAN, B_GREEN,
                              B_WHITE, B_YELLOW, B_MAGENTA, GOLD]


# func for the colors
def style(text: str, color: Color) -> str:
    return f"{color.color}{text}{RESET.color}"


def _parse_rgb(color: Color) -> tuple[int, int, int]:
    match = _re.search(r'\033\[38;2;(\d+);(\d+);(\d+)m', color.color)
    if not match:
        raise ValueError(f"'{color.name}' is not an RGB color. Use rgb() to create one.")
    return int(match.group(1)), int(match.group(2)), int(match.group(3))


def grad(text: str, first_color: Color, second_color: Color) -> str:
    """
    Converts the given text into a gradient spanning the first color and second color.
    Args:
        text: a string with the text you wish to apply the gradient to.
        first_color: a Color object that was created using rgb()
        second_color: a Color object that was created using rgb()

    Returns:
        A string that has the gradient applied to.

    Warnings:
        Using a for loop with a gradient string may not give the results you wish for.
        The color objects HAVE to be rgb or else you will receive an exception.
    """
    r1, g1, b1 = _parse_rgb(first_color)
    r2, g2, b2 = _parse_rgb(second_color)
    result = ""
    n = max(len(text) - 1, 1)
    for i, char in enumerate(text):
        t = i / n
        r = int(r1 + (r2 - r1) * t)
        g = int(g1 + (g2 - g1) * t)
        b = int(b1 + (b2 - b1) * t)
        result += f"\033[38;2;{r};{g};{b}m{char}"
    return result + RESET.color


def rgb(red: int, green: int, blue: int, name: str = "Custom RGB") -> Color:
    for channel, value in (("red", red), ("green", green), ("blue", blue)):
        if not (0 <= value <= 255):
            raise ValueError(f"Color channel '{channel}' must be 0–255, got {value}.")
    return Color(name, f"\033[38;2;{red};{green};{blue}m")


def strip(text: str) -> str:
    """Remove all ANSI escape codes from a string."""
    return _re.sub(r'\033\[[0-9;]*m', '', text)


def display_len(text: str) -> int:
    """Returns the visible length of a string, ignoring ANSI codes."""
    return len(strip(text))


def pad(text: str, width: int, align: str = 'left') -> str:
    """Pad styled text to a visible width. align: 'left', 'right', or 'center'."""
    visible = display_len(text)
    spaces = max(0, width - visible)
    if align == 'right':
        return ' ' * spaces + text
    elif align == 'center':
        left = spaces // 2
        right = spaces - left
        return ' ' * left + text + ' ' * right
    return text + ' ' * spaces


def cycle(text: str, colors: list[Color]) -> str:
    """Color each character by cycling through a list of colors."""
    if not colors:
        return text
    result = ''
    for i, char in enumerate(text):
        result += f"{colors[i % len(colors)].color}{char}"
    return result + RESET.color


def rgb_bg(red: int, green: int, blue: int, name: str = "Custom RGB BG") -> Color:
    """Create an RGB background color."""
    for channel, value in (("red", red), ("green", green), ("blue", blue)):
        if not (0 <= value <= 255):
            raise ValueError(f"Color channel '{channel}' must be 0–255, got {value}.")
    return Color(name, f"\033[48;2;{red};{green};{blue}m")


def swatch() -> None:
    """Print all named colors as a visual reference."""
    for color in custom_colors:
        print(style(f"  {color.name:<20}", color))


if __name__ == "__main__":
    # DEMO
    from random import randint
    from time import sleep


    def rv() -> int:
        return randint(0, 255)


    swatch()
    print( )

    color1: Color = rgb(rv(), rv(), rv(), "Color 1")
    color2: Color = rgb(rv(), rv(), rv(), "Color 2")
    li_text: str = ("Lorem ipsum dolor sit amet, consectetur adipiscing elit. "
                    "Nam eros diam, venenatis a tempor ut, venenatis dictum libero.")

    sleep(1)
    print(style(color1.name, color1))
    sleep(0.5)
    print(style(color2.name, color2))
    print()
    grad_text: str = grad(li_text, color1, color2)
    sleep(1)

    print(grad_text)

    sleep(1)
    print()
    input("Press enter to exit...")
