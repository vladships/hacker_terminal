#!/usr/bin/env python3
"""
Visual effects module for hacker terminal
Includes Matrix rain, glitch effects, and animations
"""

import random
import time
import os
from typing import List
from rich.console import Console
from rich.text import Text


class MatrixRain:
    """Matrix-style falling characters effect"""

    def __init__(self, console: Console, width: int = 80, height: int = 24):
        self.console = console
        self.width = width
        self.height = height
        self.chars = "ﾊﾐﾋｰｳｼﾅﾓﾆｻﾜﾂｵﾘｱﾎﾃﾏｹﾒｴｶｷﾑﾕﾗｾﾈｽﾀﾇﾍ01234567889ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        self.streams = []

        # Initialize streams
        for x in range(self.width):
            self.streams.append({
                'x': x,
                'y': random.randint(-self.height, 0),
                'speed': random.randint(1, 3),
                'length': random.randint(5, 20),
                'chars': [random.choice(self.chars) for _ in range(20)]
            })

    def update(self):
        """Update stream positions"""
        for stream in self.streams:
            stream['y'] += stream['speed']
            if stream['y'] > self.height + stream['length']:
                stream['y'] = random.randint(-20, -5)
                stream['speed'] = random.randint(1, 3)
                stream['length'] = random.randint(5, 20)
            # Randomize some characters
            if random.random() > 0.95:
                idx = random.randint(0, len(stream['chars']) - 1)
                stream['chars'][idx] = random.choice(self.chars)

    def render(self) -> List[str]:
        """Render the current frame"""
        # Create empty grid
        grid = [[' ' for _ in range(self.width)] for _ in range(self.height)]

        # Draw streams
        for stream in self.streams:
            for i in range(stream['length']):
                y = stream['y'] - i
                if 0 <= y < self.height:
                    char_idx = i % len(stream['chars'])
                    grid[y][stream['x']] = stream['chars'][char_idx]

        # Convert grid to lines
        lines = [''.join(row) for row in grid]
        return lines

    def run(self, duration: int = 10):
        """Run the Matrix rain effect"""
        start_time = time.time()
        while time.time() - start_time < duration:
            self.update()
            lines = self.render()

            # Clear and print
            os.system('clear')
            for line in lines:
                self.console.print(f"[bright_green]{line}[/bright_green]")

            time.sleep(0.05)


class GlitchEffect:
    """Glitch and corruption effects"""

    def __init__(self, console: Console):
        self.console = console
        self.glitch_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?/~`"

    def corrupt_text(self, text: str, intensity: float = 0.3) -> str:
        """Corrupt text with glitch characters"""
        result = list(text)
        num_corruptions = int(len(result) * intensity)

        for _ in range(num_corruptions):
            pos = random.randint(0, len(result) - 1)
            result[pos] = random.choice(self.glitch_chars)

        return ''.join(result)

    def glitch_animation(self, text: str, iterations: int = 10):
        """Animate glitching text"""
        for i in range(iterations):
            intensity = random.uniform(0.1, 0.5)
            corrupted = self.corrupt_text(text, intensity)

            # Random color
            colors = ["bright_red", "bright_green", "bright_cyan", "bright_magenta"]
            color = random.choice(colors)

            self.console.print(f"[{color}]{corrupted}[/{color}]")
            time.sleep(0.1)

            # Move cursor up
            print("\033[F", end="")

        # Final clean text
        self.console.print(f"[bright_green]{text}[/bright_green]")

    def screen_tear(self, lines: List[str]):
        """Simulate screen tearing effect"""
        for _ in range(5):
            offset = random.randint(-5, 5)
            for line in lines:
                if offset > 0:
                    self.console.print(' ' * offset + line)
                else:
                    self.console.print(line[abs(offset):])
            time.sleep(0.05)


class ProgressAnimations:
    """Various progress bar and loading animations"""

    def __init__(self, console: Console):
        self.console = console

    def fake_download(self, filename: str, size_mb: int = 100):
        """Simulate file download with progress"""
        from rich.progress import Progress, BarColumn, TextColumn, DownloadColumn, TransferSpeedColumn

        with Progress(
            TextColumn("[bold blue]{task.description}"),
            BarColumn(),
            DownloadColumn(),
            TransferSpeedColumn(),
            console=self.console
        ) as progress:
            task = progress.add_task(f"[green]Downloading {filename}", total=size_mb * 1024 * 1024)

            downloaded = 0
            while downloaded < size_mb * 1024 * 1024:
                chunk = random.randint(50000, 500000)
                downloaded += chunk
                progress.update(task, advance=chunk)
                time.sleep(0.02)

    def brute_force_animation(self, target: str = "admin"):
        """Simulate brute force password attempt"""
        chars = "abcdefghijklmnopqrstuvwxyz0123456789!@#$%"
        attempt = ""

        self.console.print(f"\n[yellow]>>> Brute forcing password for user '{target}'...[/yellow]\n")

        for i in range(len(target)):
            for _ in range(random.randint(5, 15)):
                attempt = target[:i] + random.choice(chars) + "*" * (len(target) - i - 1)
                self.console.print(f"[dim]Trying: {attempt}[/dim]")
                time.sleep(0.05)
                print("\033[F", end="")  # Move cursor up

            attempt = target[:i+1] + "*" * (len(target) - i - 1)
            self.console.print(f"[green]Found: {attempt}[/green]")
            time.sleep(0.2)

        self.console.print(f"\n[bright_green]✓ Password cracked: {target}[/bright_green]\n")

    def sql_injection(self):
        """Simulate SQL injection attack"""
        self.console.print("\n[yellow]>>> Attempting SQL injection...[/yellow]\n")

        payloads = [
            "' OR '1'='1",
            "admin'--",
            "' UNION SELECT NULL--",
            "1' ORDER BY 1--",
            "' UNION SELECT username, password FROM users--"
        ]

        for payload in payloads:
            self.console.print(f"[dim]Payload: {payload}[/dim]")
            time.sleep(0.3)
            if random.random() > 0.7:
                self.console.print("[red]  ✗ Blocked by WAF[/red]")
            else:
                self.console.print("[green]  ✓ Payload accepted[/green]")
            time.sleep(0.2)

        self.console.print("\n[bright_green]✓ SQL injection successful![/bright_green]")
        self.console.print("[yellow]Retrieved 1,337 database records[/yellow]\n")


class NetworkAnimations:
    """Network-related visual effects"""

    def __init__(self, console: Console):
        self.console = console

    def port_scan_animation(self, target: str = "192.168.1.1", start_port: int = 1, end_port: int = 1000):
        """Animate port scanning"""
        self.console.print(f"\n[yellow]>>> Scanning {target} ports {start_port}-{end_port}...[/yellow]\n")

        open_ports = []
        for port in range(start_port, min(start_port + 50, end_port)):
            status = "closed"
            color = "dim"

            # Randomly mark some ports as open
            if random.random() > 0.95:
                status = "OPEN"
                color = "bright_green"
                open_ports.append(port)

            self.console.print(f"[{color}]Port {port:5d}: {status}[/{color}]")
            time.sleep(0.01)

        self.console.print(f"\n[bright_green]Scan complete. Found {len(open_ports)} open ports:[/bright_green]")
        for port in open_ports:
            service = random.choice(["HTTP", "SSH", "FTP", "SMTP", "MySQL", "PostgreSQL"])
            self.console.print(f"[green]  {port} - {service}[/green]")

    def ddos_simulation(self, target: str):
        """Simulate DDoS attack visualization (purely visual)"""
        self.console.print(f"\n[red]>>> LAUNCHING DDOS ATTACK ON {target}...[/red]\n")
        self.console.print("[yellow]⚠ WARNING: This is a SIMULATION only! ⚠[/yellow]\n")

        bots = 50
        self.console.print(f"[green]Activating {bots} bot nodes...[/green]\n")

        for i in range(20):
            packets = random.randint(1000, 9999)
            bandwidth = random.randint(10, 500)
            self.console.print(f"[bright_red]>>> Sending {packets} packets/sec | {bandwidth} Mbps | Bots: {bots}[/bright_red]")
            time.sleep(0.1)

        self.console.print(f"\n[bright_green]Target saturated. Attack successful.[/bright_green]\n")


class ASCIIArt:
    """ASCII art and banners"""

    SKULL = """
                    _,.-------.,_
                ,;~'             '~;,
              ,;                     ;,
             ;                         ;
            ,'                         ',
           ,;                           ;,
           ; ;      .           .      ; ;
           | ;   ______       ______   ; |
           |  `/~"     ~" . "~     "~\\'  |
           |  ~  ,-~~~^~, | ,~^~~~-,  ~  |
            |   |        }:{        |   |
            |   l       / | \\       !   |
            .~  (__,.--" .^. "--.,__)  ~.
            |     ---;' / | \\ `;---     |
             \\__.       \\/^\\/       .__/
              V| \\                 / |V
               | |T~\\___!___!___/~T| |
               | |`IIII_I_I_I_IIII'| |
               |  \\,III I I I III,/  |
                \\   `~~~~~~~~~~'    /
                  \\   .       .   /
                    \\.    ^    ./
                      ^~~~^~~~^
    """

    WARNING = """
    ╔════════════════════════════════════════════════╗
    ║  ⚠⚠⚠  WARNING: UNAUTHORIZED ACCESS  ⚠⚠⚠     ║
    ║                                                ║
    ║  This system is for authorized users only.    ║
    ║  All activities are monitored and logged.     ║
    ║  Violators will be prosecuted.                ║
    ╚════════════════════════════════════════════════╝
    """

    ACCESS_GRANTED = """
    ╔═══════════════════════════════════════════════╗
    ║                                               ║
    ║         █████╗  ██████╗ ██████╗███████╗      ║
    ║        ██╔══██╗██╔════╝██╔════╝██╔════╝      ║
    ║        ███████║██║     ██║     █████╗        ║
    ║        ██╔══██║██║     ██║     ██╔══╝        ║
    ║        ██║  ██║╚██████╗╚██████╗███████╗      ║
    ║        ╚═╝  ╚═╝ ╚═════╝ ╚═════╝╚══════╝      ║
    ║                                               ║
    ║              GRANTED - LEVEL 5                ║
    ║                                               ║
    ╚═══════════════════════════════════════════════╝
    """

    ACCESS_DENIED = """
    ╔═══════════════════════════════════════════════╗
    ║                                               ║
    ║        ██████╗ ███████╗███╗   ██╗██╗         ║
    ║        ██╔══██╗██╔════╝████╗  ██║██║         ║
    ║        ██║  ██║█████╗  ██╔██╗ ██║██║         ║
    ║        ██║  ██║██╔══╝  ██║╚██╗██║██║         ║
    ║        ██████╔╝███████╗██║ ╚████║███████╗    ║
    ║        ╚═════╝ ╚══════╝╚═╝  ╚═══╝╚══════╝    ║
    ║                                               ║
    ║                ACCESS DENIED                  ║
    ║                                               ║
    ╚═══════════════════════════════════════════════╝
    """
