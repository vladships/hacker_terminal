#!/usr/bin/env python3
"""
Example: Custom hacking sequence
Shows how to create your own hacking sequences
"""

import sys
import time
sys.path.insert(0, '..')

from rich.console import Console
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn
import random


def custom_hack_sequence(target: str):
    """Create your own custom hacking sequence"""
    console = Console()

    console.print(f"\n[bright_red]═══════════════════════════════════════[/bright_red]")
    console.print(f"[bright_red]    CUSTOM HACK: {target}[/bright_red]")
    console.print(f"[bright_red]═══════════════════════════════════════[/bright_red]\n")

    # Phase 1: Your custom phase
    console.print("[yellow]>>> Scanning for vulnerabilities...[/yellow]")
    time.sleep(1)

    vulnerabilities = ["SQL Injection", "XSS", "CSRF", "Buffer Overflow"]
    for vuln in vulnerabilities:
        console.print(f"[green]  Found: {vuln}[/green]")
        time.sleep(0.3)

    # Phase 2: Custom progress bar
    console.print("\n[yellow]>>> Exploiting vulnerabilities...[/yellow]")

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        console=console
    ) as progress:
        task = progress.add_task("[green]Injecting payload...", total=100)
        for i in range(100):
            progress.update(task, advance=1)
            time.sleep(0.03)

    # Phase 3: Success
    console.print("\n[bright_green]✓ TARGET COMPROMISED![/bright_green]")
    console.print(f"[green]Access level: ROOT[/green]")
    console.print(f"[green]Backdoor installed: YES[/green]\n")


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "example.com"
    custom_hack_sequence(target)
