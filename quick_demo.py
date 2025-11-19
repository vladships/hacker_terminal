#!/usr/bin/env python3
"""
Quick demo script - showcases key features
"""

import time
import sys
from rich.console import Console

# Add parent directory to path
sys.path.insert(0, '.')

from enhanced_terminal import EnhancedHackerTerminal


def run_demo():
    """Run a quick demonstration"""
    console = Console()

    console.print("\n[bold bright_green]╔═══════════════════════════════════════════════════════════════╗[/bold bright_green]")
    console.print("[bold bright_green]║         Hollywood Hacker Terminal - Quick Demo              ║[/bold bright_green]")
    console.print("[bold bright_green]╚═══════════════════════════════════════════════════════════════╝[/bold bright_green]\n")

    console.print("[yellow]This demo will showcase the key features of the terminal.[/yellow]")
    console.print("[yellow]Press CTRL+C to skip any section.\n[/yellow]")

    time.sleep(2)

    # Create terminal instance
    terminal = EnhancedHackerTerminal(enable_sound=False, enable_recording=False)

    try:
        # Demo 1: Boot sequence
        console.print("\n[bright_cyan]═══ Demo 1: Boot Sequence ═══[/bright_cyan]\n")
        time.sleep(1)
        terminal.boot_sequence()
        time.sleep(2)

        # Demo 2: Banner
        console.print("\n[bright_cyan]═══ Demo 2: Main Interface ═══[/bright_cyan]\n")
        time.sleep(1)
        terminal.show_banner()
        time.sleep(2)

        # Demo 3: Fake hack
        console.print("\n[bright_cyan]═══ Demo 3: Fake Hacking Sequence ═══[/bright_cyan]\n")
        time.sleep(1)
        terminal.mega_hack_sequence("db-server-01.corp.local")
        time.sleep(3)

        # Demo 4: Real system stats
        console.print("\n[bright_cyan]═══ Demo 4: Real System Monitoring ═══[/bright_cyan]\n")
        time.sleep(1)
        terminal.show_system_dashboard()
        time.sleep(3)

        # Demo 5: Matrix effect
        console.print("\n[bright_cyan]═══ Demo 5: Matrix Effect (5 seconds) ═══[/bright_cyan]\n")
        time.sleep(1)
        from effects import MatrixRain
        matrix = MatrixRain(console, width=80, height=20)
        matrix.run(duration=5)

        # Demo 6: Visual effects
        console.print("\n[bright_cyan]═══ Demo 6: Visual Effects ═══[/bright_cyan]\n")
        time.sleep(1)

        # Hex dump
        console.print("[green]Hex dump:[/green]\n")
        import random
        for i in range(10):
            addr = f"{i * 16:08x}"
            hex_bytes = ' '.join(f"{random.randint(0, 255):02x}" for _ in range(16))
            ascii_chars = ''.join(random.choice('abcdefghijklmnopqrstuvwxyz0123456789.') for _ in range(16))
            console.print(f"[dim]{addr}[/dim]  [bright_green]{hex_bytes}[/bright_green]  [yellow]{ascii_chars}[/yellow]")
            time.sleep(0.1)

        time.sleep(2)

        # Demo complete
        console.print("\n[bold bright_green]╔═══════════════════════════════════════════════════════════════╗[/bold bright_green]")
        console.print("[bold bright_green]║                    Demo Complete!                            ║[/bold bright_green]")
        console.print("[bold bright_green]╚═══════════════════════════════════════════════════════════════╝[/bold bright_green]\n")

        console.print("[yellow]To run the full interactive terminal:[/yellow]")
        console.print("[bright_cyan]  python3 enhanced_terminal.py[/bright_cyan]\n")

        console.print("[yellow]Available commands:[/yellow]")
        console.print("[bright_green]  /hack <target>[/bright_green]  - Execute hacking sequence")
        console.print("[bright_green]  /status[/bright_green]         - Show system stats")
        console.print("[bright_green]  /matrix[/bright_green]         - Matrix rain effect")
        console.print("[bright_green]  /help[/bright_green]           - Show all commands\n")

    except KeyboardInterrupt:
        console.print("\n\n[yellow]Demo interrupted by user.[/yellow]\n")
    except Exception as e:
        console.print(f"\n[red]Error during demo: {e}[/red]\n")


if __name__ == "__main__":
    run_demo()
