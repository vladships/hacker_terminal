#!/usr/bin/env python3
"""
Example: Matrix rain screensaver
Fullscreen Matrix falling characters effect
"""

import sys
import time
import random
sys.path.insert(0, '..')

from rich.console import Console
from effects import MatrixRain


def matrix_screensaver(duration: int = 60):
    """Run Matrix rain as screensaver"""
    console = Console()

    console.clear()
    console.print("[bright_green]ENTERING THE MATRIX...[/bright_green]")
    console.print("[dim]Press CTRL+C to exit[/dim]\n")

    time.sleep(2)

    # Create Matrix rain effect
    matrix = MatrixRain(console, width=80, height=24)

    try:
        matrix.run(duration=duration)
    except KeyboardInterrupt:
        console.clear()
        console.print("\n[bright_green]Exiting the Matrix...[/bright_green]\n")


if __name__ == "__main__":
    duration = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    matrix_screensaver(duration)
