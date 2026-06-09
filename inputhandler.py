"""
INPUTHANDLER
PART OF JK'S CUSTOM LIBRARIES

This library exists to give devs an easy way to read keypresses.

Created by JK
Copyright 2026
"""

import os
import sys

if os.name == 'nt':
    import msvcrt
else:
    import tty
    import termios


def get_key() -> str:
    """Read a single keypress without requiring Enter."""
    if os.name == 'nt':
        ch = msvcrt.getch()
        # Arrow keys on Windows send two bytes: b'\xe0' then a code
        if ch in (b'\xe0', b'\x00'):
            ch2 = msvcrt.getch()
            return {
                b'H': 'UP', b'P': 'DOWN',
                b'K': 'LEFT', b'M': 'RIGHT',
            }.get(ch2, f'SPECIAL_{ch2.hex()}')
        return ch.decode('utf-8', errors='replace')
    else:
        fd = sys.stdin.fileno()
        old = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            ch = sys.stdin.read(1)
            # Arrow keys on Unix send ESC + [ + letter
            if ch == '\x1b':
                ch2 = sys.stdin.read(2)
                return {
                    '[A': 'UP', '[B': 'DOWN',
                    '[C': 'RIGHT', '[D': 'LEFT',
                }.get(ch2, 'ESC')
            return ch
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old)


def wait_for_enter() -> None:
    """Block until Enter is pressed."""
    while get_key() not in ('\r', '\n'):
        pass


def choose(options: list[str], prompt: str = '') -> int | None:
    if not options:
        return None

    try:
        from .consolecontroller import Cursor, Line
    except ModuleNotFoundError:
        print("inputhandler: choose() has been disabled.")
        return None

    selected = 0
    if prompt:
        print(prompt)

    def render(first: bool = False) -> None:
        if not first:
            Cursor.move_up(len(options))
        for i, option in enumerate(options):
            Line.clear()
            prefix = '> ' if i == selected else '  '
            print(f"{prefix}{option}")

    render(first=True)
    Cursor.hide()
    try:
        while True:
            pressed_key = get_key()
            if pressed_key == 'UP':
                selected = (selected - 1) % len(options)
            elif pressed_key == 'DOWN':
                selected = (selected + 1) % len(options)
            elif pressed_key in ('\r', '\n'):
                Cursor.move_up(len(options))
                for _ in options:
                    Line.clear()
                    Cursor.move_down(1)
                Cursor.move_up(len(options))
                return selected
            render()
    finally:
        Cursor.show()


if __name__ == "__main__":
    from time import sleep

    print("press a key: ")
    key = get_key()
    print(f"you pressed {key}")
    sleep(1)
    op: list[str] = [
        "a",
        "d",
        "s"
    ]
    chosen = choose(op, prompt="Choose your option: (MOVE USING ARROW KEYS)")
    print(f"you chose {chosen}")
    sleep(3)
