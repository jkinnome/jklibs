"""
PACKAGESETUP
PART OF JK'S CUSTOM LIBRARIES

This library exists to allow the user to automatically install all required external libraries

Created by JK
Copyright 2026
"""

import importlib.util
import pathlib
import subprocess
import sys


def ensure_packages(required: dict[str, str]) -> bool:
    missing = [
        pip_name
        for import_name, pip_name in required.items()
        if importlib.util.find_spec(import_name) is None
    ]

    if missing:
        print(f"Installing {', '.join(missing)}...")
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", *missing],
            stdout=subprocess.DEVNULL,  # hide noisy pip output
            stderr=subprocess.DEVNULL
        )
        print("Done.")
        return True
    return False


def setup(path: pathlib.Path, required: dict[str, str], silent: bool = False) -> None:
    path = path / "installed.flag"
    if not path.exists():
        print("First run detected, Installing PIP...")
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "--upgrade", "pip", "--quiet"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        print("Done.")
        path.touch()

    if not ensure_packages(required) and not silent:
        print("Everything is already installed.")
