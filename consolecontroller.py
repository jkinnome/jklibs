"""
CONSOLE CONTROLLER
PART OF JK'S CUSTOM LIBRARIES

This library exists to allow the user to easily execute simple commands in their terminal

Created by JK
Copyright 2026
"""

import os
import subprocess
import sys

if not sys.stdout.isatty():
    sys.stderr.write(
        "consolecontroller: WARNING - The program is not running on a terminal, some things may not work as expected.\n")


class Cursor:
    @staticmethod
    def move_up(lines: int = 1) -> None:
        sys.stdout.write(f'\033[{lines}A')
        sys.stdout.flush()

    @staticmethod
    def move_down(lines: int = 1) -> None:
        sys.stdout.write(f'\033[{lines}B')
        sys.stdout.flush()

    @staticmethod
    def move_right(cols: int = 1) -> None:
        sys.stdout.write(f'\033[{cols}C')
        sys.stdout.flush()

    @staticmethod
    def move_left(cols: int = 1) -> None:
        sys.stdout.write(f'\033[{cols}D')
        sys.stdout.flush()

    @staticmethod
    def move_to(row: int = 1, col: int = 1) -> None:
        """Move cursor to absolute position. Top-left is (1, 1)."""
        sys.stdout.write(f'\033[{row};{col}H')
        sys.stdout.flush()

    @staticmethod
    def save() -> None:
        """Save current cursor position."""
        sys.stdout.write('\033[s')
        sys.stdout.flush()

    @staticmethod
    def restore() -> None:
        """Restore cursor to last saved position."""
        sys.stdout.write('\033[u')
        sys.stdout.flush()

    @staticmethod
    def hide() -> None:
        sys.stdout.write('\033[?25l')
        sys.stdout.flush()

    @staticmethod
    def show() -> None:
        sys.stdout.write('\033[?25h')
        sys.stdout.flush()


class Line:
    @staticmethod
    def clear() -> None:
        """Clear the entire current line."""
        sys.stdout.write('\033[2K\r')
        sys.stdout.flush()

    @staticmethod
    def clear_after() -> None:
        """Clear from cursor to end of line."""
        sys.stdout.write('\033[0K')
        sys.stdout.flush()

    @staticmethod
    def clear_before() -> None:
        """Clear from start of line to cursor."""
        sys.stdout.write('\033[1K')
        sys.stdout.flush()


class Terminal:
    @staticmethod
    def get_size() -> tuple[int, int]:
        """Returns (columns, rows) of the terminal."""
        size = os.get_terminal_size()
        return size.columns, size.lines

    @staticmethod
    def get_width() -> int:
        return os.get_terminal_size().columns

    @staticmethod
    def get_height() -> int:
        return os.get_terminal_size().lines

    @staticmethod
    def beep() -> None:
        """Ring the terminal bell."""
        sys.stdout.write('\a')
        sys.stdout.flush()

    @staticmethod
    def set_title(title: str) -> None:
        """Set the terminal window title."""
        sys.stdout.write(f"\033]0;{title}\007")
        sys.stdout.flush()

    @staticmethod
    def clear_screen() -> None:
        if sys.stdout.isatty():
            subprocess.run("cls" if os.name == "nt" else "clear", shell=True)
        else:
            print("\n" * 100)

    @staticmethod
    def clear_screen_ansi() -> None:
        sys.stdout.write('\033[2J\033[H')
        sys.stdout.flush()

    @staticmethod
    def print_divider(char: str = '─') -> None:
        width = Terminal.get_width()
        sys.stdout.write(char * width + '\n')
        sys.stdout.flush()


class ProgressBar:
    def __init__(self, total: int, width: int = 30, fill: str = '█',
                 empty: str = '░', prefix: str = '') -> None:
        self.total = total
        self.current = 0
        self.width = width
        self.fill = fill
        self.empty = empty
        self.prefix = prefix

    def advance(self, amount: int = 1, include_render: bool = True) -> None:
        self.current = min(self.current + amount, self.total)
        if include_render:
            self.render()

    def reset(self) -> None:
        self.current = 0

    def render(self) -> None:
        pct = self.current / self.total if self.total > 0 else 1.0
        filled = int(self.width * pct)
        full_bar = self.fill * filled + self.empty * (self.width - filled)
        sys.stdout.write(f"\r{self.prefix} [{full_bar}] {int(pct * 100)}%")
        sys.stdout.flush()
        if self.current >= self.total:
            print()


class Screen:
    @staticmethod
    def enter_alt() -> None:
        """Switch to alternate screen buffer."""
        sys.stdout.write('\033[?1049h')
        sys.stdout.flush()

    @staticmethod
    def exit_alt() -> None:
        """Return to normal screen buffer."""
        sys.stdout.write('\033[?1049l')
        sys.stdout.flush()

    @staticmethod
    def scroll_up(lines: int = 1) -> None:
        sys.stdout.write(f'\033[{lines}S')
        sys.stdout.flush()

    @staticmethod
    def scroll_down(lines: int = 1) -> None:
        sys.stdout.write(f'\033[{lines}T')
        sys.stdout.flush()


if __name__ == "__main__":
    # DEMO
    from time import sleep

    cursor = Cursor()
    terminal = Terminal()
    line = Line()
    bar = ProgressBar(100, prefix=f'Loading...', width=100)
    screen = Screen()

    try:
        terminal.set_title("Console Controller")
        cursor.hide()

        for _ in range(100):
            bar.advance()
            sleep(0.05)

        sleep(2)
        cursor.move_up(1)
        line.clear()

        print("Console Controller")
        sleep(3)
        print("Opening new screen...")
        sleep(2)
        for i in range(100):
            print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
            sleep(0.01)

        screen.enter_alt()
        terminal.clear_screen_ansi()
        sleep(1)
        print("New screen entered!")
        sleep(2)
        print("Exiting new screen...")
        sleep(3)
        screen.exit_alt()
        sleep(5)
        print()
        print()
        print("Back in screen 1!")

    finally:
        cursor.show()
