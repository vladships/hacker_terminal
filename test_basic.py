#!/usr/bin/env python3
"""
Basic functionality test
"""

import sys
from rich.console import Console

console = Console()

def test_imports():
    """Test all imports"""
    console.print("[yellow]Testing imports...[/yellow]")

    try:
        import rich
        console.print("[green]✓ rich[/green]")
    except ImportError as e:
        console.print(f"[red]✗ rich: {e}[/red]")
        return False

    try:
        import psutil
        console.print("[green]✓ psutil[/green]")
    except ImportError as e:
        console.print(f"[red]✗ psutil: {e}[/red]")
        return False

    try:
        from effects import MatrixRain, GlitchEffect, ASCIIArt
        console.print("[green]✓ effects module[/green]")
    except ImportError as e:
        console.print(f"[red]✗ effects: {e}[/red]")
        return False

    try:
        from sound_effects import SoundPlayer
        console.print("[green]✓ sound_effects module[/green]")
    except ImportError as e:
        console.print(f"[red]✗ sound_effects: {e}[/red]")
        return False

    try:
        from session_recorder import TerminalRecorder
        console.print("[green]✓ session_recorder module[/green]")
    except ImportError as e:
        console.print(f"[red]✗ session_recorder: {e}[/red]")
        return False

    return True


def test_basic_features():
    """Test basic features"""
    console.print("\n[yellow]Testing basic features...[/yellow]")

    try:
        # Test system stats
        import psutil
        cpu = psutil.cpu_percent(interval=0.1)
        mem = psutil.virtual_memory()
        console.print(f"[green]✓ CPU usage: {cpu}%[/green]")
        console.print(f"[green]✓ Memory usage: {mem.percent}%[/green]")
    except Exception as e:
        console.print(f"[red]✗ System stats: {e}[/red]")
        return False

    try:
        # Test effects
        from effects import GlitchEffect
        glitch = GlitchEffect(console)
        text = "TEST"
        corrupted = glitch.corrupt_text(text, 0.2)
        console.print(f"[green]✓ Glitch effect: {corrupted}[/green]")
    except Exception as e:
        console.print(f"[red]✗ Effects: {e}[/red]")
        return False

    return True


def test_hacker_terminal():
    """Test main terminal class"""
    console.print("\n[yellow]Testing HackerTerminal class...[/yellow]")

    try:
        from hacker_terminal import HackerTerminal
        terminal = HackerTerminal()
        console.print("[green]✓ HackerTerminal initialized[/green]")

        # Test stats generation
        stats = terminal.get_system_stats()
        console.print("[green]✓ System stats table generated[/green]")

        return True
    except Exception as e:
        console.print(f"[red]✗ HackerTerminal: {e}[/red]")
        import traceback
        traceback.print_exc()
        return False


def test_enhanced_terminal():
    """Test enhanced terminal class"""
    console.print("\n[yellow]Testing EnhancedHackerTerminal class...[/yellow]")

    try:
        from enhanced_terminal import EnhancedHackerTerminal
        terminal = EnhancedHackerTerminal(enable_sound=False, enable_recording=False)
        console.print("[green]✓ EnhancedHackerTerminal initialized[/green]")

        return True
    except Exception as e:
        console.print(f"[red]✗ EnhancedHackerTerminal: {e}[/red]")
        import traceback
        traceback.print_exc()
        return False


def main():
    console.print("\n[bold bright_green]╔═══════════════════════════════════════╗[/bold bright_green]")
    console.print("[bold bright_green]║   Hacker Terminal - Basic Tests     ║[/bold bright_green]")
    console.print("[bold bright_green]╚═══════════════════════════════════════╝[/bold bright_green]\n")

    all_passed = True

    if not test_imports():
        all_passed = False

    if not test_basic_features():
        all_passed = False

    if not test_hacker_terminal():
        all_passed = False

    if not test_enhanced_terminal():
        all_passed = False

    console.print("\n" + "="*50)
    if all_passed:
        console.print("[bold green]✓ ALL TESTS PASSED![/bold green]")
        console.print("\n[yellow]You can now run:[/yellow]")
        console.print("[bright_cyan]  python3 hacker_terminal.py[/bright_cyan]")
        console.print("[bright_cyan]  python3 enhanced_terminal.py[/bright_cyan]")
        console.print("[bright_cyan]  python3 quick_demo.py[/bright_cyan]")
        return 0
    else:
        console.print("[bold red]✗ SOME TESTS FAILED[/bold red]")
        console.print("\n[yellow]Check the errors above and install missing dependencies.[/yellow]")
        return 1


if __name__ == "__main__":
    sys.exit(main())
