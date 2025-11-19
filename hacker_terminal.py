#!/usr/bin/env python3
"""
Hollywood-Style Hacker Terminal
A cinematic terminal interface with real system monitoring
"""

import os
import sys
import time
import random
import threading
from datetime import datetime
from typing import List, Tuple

from rich.console import Console, Group
from rich.live import Live
from rich.panel import Panel
from rich.layout import Layout
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn
from rich.text import Text
from rich.align import Align
from rich.columns import Columns
from rich import box
import psutil

# Try importing optional dependencies
try:
    import nmap
    NMAP_AVAILABLE = True
except ImportError:
    NMAP_AVAILABLE = False

try:
    import pygame
    SOUND_AVAILABLE = True
except ImportError:
    SOUND_AVAILABLE = False


class HackerTerminal:
    """Main hacker terminal application"""

    def __init__(self):
        self.console = Console()
        self.running = True
        self.matrix_running = False
        self.command_history = []

        # Color scheme - Matrix green
        self.primary_color = "bright_green"
        self.secondary_color = "green"
        self.danger_color = "bright_red"
        self.warning_color = "bright_yellow"

        # Fake data generators
        self.fake_ips = self._generate_fake_ips()
        self.fake_passwords = ["p@ssw0rd", "admin123", "qwerty", "letmein", "root123"]
        self.fake_targets = ["mainframe.corp.local", "db-server-01", "firewall-gw", "vpn.company.com"]

        # Initialize sound if available
        if SOUND_AVAILABLE:
            pygame.mixer.init()

    def _generate_fake_ips(self) -> List[str]:
        """Generate fake IP addresses"""
        ips = []
        for _ in range(50):
            ip = f"{random.randint(1, 255)}.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(1, 255)}"
            ips.append(ip)
        return ips

    def clear_screen(self):
        """Clear the terminal screen"""
        os.system('clear' if os.name != 'nt' else 'cls')

    def play_sound(self, sound_type: str):
        """Play sound effects"""
        if not SOUND_AVAILABLE:
            return
        # Placeholder for sound implementation
        pass

    def typewriter_effect(self, text: str, speed: float = 0.03, color: str = "bright_green"):
        """Print text with typewriter effect"""
        styled_text = Text()
        for char in text:
            styled_text.append(char, style=color)
            self.console.print(styled_text, end="")
            time.sleep(speed)
        self.console.print()

    def glitch_text(self, text: str) -> str:
        """Add glitch effect to text"""
        glitch_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        result = list(text)
        for i in range(len(result) // 10):  # Glitch 10% of characters
            pos = random.randint(0, len(result) - 1)
            result[pos] = random.choice(glitch_chars)
        return ''.join(result)

    def show_banner(self):
        """Display the main banner"""
        self.clear_screen()
        banner = """
╔═══════════════════════════════════════════════════════════════════╗
║                                                                   ║
║   ██╗  ██╗ █████╗  ██████╗██╗  ██╗███████╗██████╗                ║
║   ██║  ██║██╔══██╗██╔════╝██║ ██╔╝██╔════╝██╔══██╗               ║
║   ███████║███████║██║     █████╔╝ █████╗  ██████╔╝               ║
║   ██╔══██║██╔══██║██║     ██╔═██╗ ██╔══╝  ██╔══██╗               ║
║   ██║  ██║██║  ██║╚██████╗██║  ██╗███████╗██║  ██║               ║
║   ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝               ║
║                                                                   ║
║            T E R M I N A L   v3.1.4   [CLASSIFIED]               ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
        """

        self.console.print(banner, style=self.primary_color)
        self.console.print(f"\n[{self.warning_color}]⚠  WARNING: UNAUTHORIZED ACCESS WILL BE PROSECUTED ⚠[/{self.warning_color}]\n")
        self.console.print(f"[{self.secondary_color}]System initialized at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}[/{self.secondary_color}]")
        self.console.print(f"[{self.secondary_color}]Connection established to MAINFRAME-ALPHA[/{self.secondary_color}]\n")

    def fake_boot_sequence(self):
        """Show fake boot sequence"""
        self.clear_screen()
        boot_messages = [
            "Initializing neural network interface...",
            "Loading quantum encryption modules...",
            "Establishing satellite uplink...",
            "Bypassing security protocols...",
            "Injecting backdoor payload...",
            "Synchronizing with global network...",
            "Activating stealth mode...",
            "System ready."
        ]

        for msg in boot_messages:
            status = random.choice(["[OK]", "[✓]", "[DONE]"])
            self.console.print(f"[{self.secondary_color}]{msg}[/{self.secondary_color}] [{self.primary_color}]{status}[/{self.primary_color}]")
            time.sleep(random.uniform(0.2, 0.5))

        time.sleep(1)

    def fake_hack_sequence(self, target: str):
        """Execute fake hacking sequence"""
        self.console.print(f"\n[{self.primary_color}]═══════════════════════════════════════════════════════════════════[/{self.primary_color}]")
        self.console.print(f"[{self.danger_color}]INITIATING ATTACK ON: {target}[/{self.danger_color}]")
        self.console.print(f"[{self.primary_color}]═══════════════════════════════════════════════════════════════════[/{self.primary_color}]\n")

        # Phase 1: Reconnaissance
        self.typewriter_effect(">>> Scanning network topology...", 0.02)
        time.sleep(0.5)
        for _ in range(5):
            ip = random.choice(self.fake_ips)
            port = random.randint(1, 65535)
            self.console.print(f"[{self.secondary_color}]Found open port {port} on {ip}[/{self.secondary_color}]")
            time.sleep(0.1)

        # Phase 2: Firewall bypass
        self.console.print(f"\n[{self.warning_color}]>>> Bypassing firewall...[/{self.warning_color}]")
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
            console=self.console
        ) as progress:
            task = progress.add_task("[green]Exploiting buffer overflow...", total=100)
            for i in range(100):
                progress.update(task, advance=1)
                time.sleep(0.02)

        self.console.print(f"[{self.primary_color}]✓ Firewall bypassed![/{self.primary_color}]")

        # Phase 3: Password cracking
        self.console.print(f"\n[{self.warning_color}]>>> Cracking authentication...[/{self.warning_color}]")
        for _ in range(8):
            fake_pass = ''.join(random.choices('abcdefghijklmnopqrstuvwxyz0123456789!@#$%', k=12))
            self.console.print(f"[{self.secondary_color}]Trying: {fake_pass}[/{self.secondary_color}]")
            time.sleep(0.15)

        password = random.choice(self.fake_passwords)
        self.console.print(f"[{self.primary_color}]✓ Password found: {password}[/{self.primary_color}]")

        # Phase 4: Database access
        self.console.print(f"\n[{self.warning_color}]>>> Accessing database...[/{self.warning_color}]")
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
            console=self.console
        ) as progress:
            task = progress.add_task("[green]Decrypting AES-256...", total=100)
            for i in range(100):
                progress.update(task, advance=1)
                time.sleep(0.03)

        # Phase 5: Data exfiltration
        self.console.print(f"\n[{self.warning_color}]>>> Downloading sensitive files...[/{self.warning_color}]")
        files = ["credentials.db", "financial_records.xlsx", "employee_data.csv", "passwords.txt", "secret_keys.pem"]
        for file in files:
            size = random.randint(100, 9999)
            self.console.print(f"[{self.secondary_color}]Downloaded: {file} ({size} KB)[/{self.secondary_color}]")
            time.sleep(0.2)

        # Success message
        time.sleep(0.5)
        self.console.print(f"\n[{self.primary_color}]{'='*67}[/{self.primary_color}]")
        self.console.print(f"[{self.danger_color} bold]    ╔═══════════════════════════════════╗[/{self.danger_color} bold]")
        self.console.print(f"[{self.danger_color} bold]    ║    ACCESS GRANTED - LEVEL 5      ║[/{self.danger_color} bold]")
        self.console.print(f"[{self.danger_color} bold]    ╚═══════════════════════════════════╝[/{self.danger_color} bold]")
        self.console.print(f"[{self.primary_color}]{'='*67}[/{self.primary_color}]\n")

    def get_system_stats(self) -> Table:
        """Get real system statistics"""
        table = Table(title="SYSTEM STATUS", box=box.DOUBLE_EDGE, style=self.primary_color, title_style=f"bold {self.danger_color}")

        table.add_column("Metric", style=self.secondary_color, no_wrap=True)
        table.add_column("Value", style=self.primary_color)
        table.add_column("Status", style=self.warning_color)

        # CPU
        cpu_percent = psutil.cpu_percent(interval=0.1)
        cpu_status = "🔥 HIGH" if cpu_percent > 70 else "✓ NORMAL"
        table.add_row("CPU Usage", f"{cpu_percent}%", cpu_status)

        # Memory
        mem = psutil.virtual_memory()
        mem_status = "🔥 HIGH" if mem.percent > 80 else "✓ NORMAL"
        table.add_row("RAM Usage", f"{mem.percent}% ({mem.used // (1024**3)}GB / {mem.total // (1024**3)}GB)", mem_status)

        # Disk
        disk = psutil.disk_usage('/')
        disk_status = "⚠ LOW" if disk.percent > 90 else "✓ NORMAL"
        table.add_row("Disk Usage", f"{disk.percent}% ({disk.used // (1024**3)}GB / {disk.total // (1024**3)}GB)", disk_status)

        # Network
        net_io = psutil.net_io_counters()
        table.add_row("Network Sent", f"{net_io.bytes_sent // (1024**2)} MB", "✓ ACTIVE")
        table.add_row("Network Recv", f"{net_io.bytes_recv // (1024**2)} MB", "✓ ACTIVE")

        # Processes
        table.add_row("Running Processes", str(len(psutil.pids())), "✓ ACTIVE")

        return table

    def get_top_processes(self) -> Table:
        """Get top processes by CPU usage"""
        table = Table(title="TOP PROCESSES", box=box.DOUBLE_EDGE, style=self.primary_color, title_style=f"bold {self.danger_color}")

        table.add_column("PID", style=self.secondary_color)
        table.add_column("Name", style=self.primary_color)
        table.add_column("CPU %", style=self.warning_color)
        table.add_column("Memory %", style=self.warning_color)

        # Get all processes and sort by CPU
        processes = []
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
            try:
                processes.append(proc.info)
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass

        processes.sort(key=lambda x: x['cpu_percent'] or 0, reverse=True)

        # Show top 10
        for proc in processes[:10]:
            table.add_row(
                str(proc['pid']),
                proc['name'][:30],
                f"{proc['cpu_percent']:.1f}",
                f"{proc['memory_percent']:.1f}"
            )

        return table

    def scan_ports(self):
        """Scan local ports"""
        self.console.print(f"\n[{self.warning_color}]>>> Scanning local ports...[/{self.warning_color}]\n")

        table = Table(title="OPEN PORTS", box=box.DOUBLE_EDGE, style=self.primary_color, title_style=f"bold {self.danger_color}")
        table.add_column("Port", style=self.secondary_color)
        table.add_column("Status", style=self.primary_color)
        table.add_column("Process", style=self.warning_color)

        # Get network connections
        connections = psutil.net_connections(kind='inet')
        ports_seen = set()

        for conn in connections:
            if conn.status == 'LISTEN' and conn.laddr.port not in ports_seen:
                ports_seen.add(conn.laddr.port)
                try:
                    proc = psutil.Process(conn.pid)
                    proc_name = proc.name()
                except:
                    proc_name = "Unknown"

                table.add_row(
                    str(conn.laddr.port),
                    "LISTENING",
                    proc_name
                )

        self.console.print(table)

    def show_hex_dump(self, lines: int = 20):
        """Show fake hex dump"""
        self.console.print(f"\n[{self.secondary_color}]>>> Memory dump:[/{self.secondary_color}]\n")

        for i in range(lines):
            addr = f"{i * 16:08x}"
            hex_part = ' '.join(f"{random.randint(0, 255):02x}" for _ in range(16))
            ascii_part = ''.join(random.choice('abcdefghijklmnopqrstuvwxyz0123456789.') for _ in range(16))

            self.console.print(f"[{self.secondary_color}]{addr}[/{self.secondary_color}]  [{self.primary_color}]{hex_part}[/{self.primary_color}]  [{self.warning_color}]{ascii_part}[/{self.warning_color}]")
            time.sleep(0.05)

    def matrix_rain(self, duration: int = 10):
        """Show Matrix falling characters effect"""
        self.console.print(f"\n[{self.primary_color}]>>> ENTERING THE MATRIX...[/{self.primary_color}]\n")
        time.sleep(1)

        # Simple version - just scrolling random characters
        chars = "ﾊﾐﾋｰｳｼﾅﾓﾆｻﾜﾂｵﾘｱﾎﾃﾏｹﾒｴｶｷﾑﾕﾗｾﾈｽﾀﾇﾍ01234567889ABCDEFGHIJKLMNOPQRSTUVWXYZ"

        start_time = time.time()
        while time.time() - start_time < duration:
            line = ''.join(random.choice(chars) for _ in range(80))
            self.console.print(f"[{self.primary_color}]{line}[/{self.primary_color}]")
            time.sleep(0.05)

    def fake_compilation(self):
        """Show fake code compilation"""
        self.console.print(f"\n[{self.warning_color}]>>> Compiling exploit...[/{self.warning_color}]\n")

        files = [
            "exploit.c", "payload.asm", "shellcode.c", "bypass.cpp",
            "injection.c", "rootkit.c", "backdoor.c", "privilege_escalation.c"
        ]

        for file in files:
            self.console.print(f"[{self.secondary_color}]Compiling {file}...[/{self.secondary_color}]")
            time.sleep(random.uniform(0.2, 0.5))
            if random.random() > 0.8:
                self.console.print(f"[{self.warning_color}]  Warning: implicit declaration of function 'backdoor'[/{self.warning_color}]")
            self.console.print(f"[{self.primary_color}]  ✓ Success[/{self.primary_color}]")

        self.console.print(f"\n[{self.primary_color}]Build complete. Binary: exploit.elf[/{self.primary_color}]")

    def show_network_map(self):
        """Display fake network topology"""
        self.console.print(f"\n[{self.primary_color}]NETWORK TOPOLOGY MAP[/{self.primary_color}]\n")

        network_art = """
                        [INTERNET]
                            |
                    [FIREWALL: 192.168.1.1]
                            |
                +-----------+-----------+
                |           |           |
            [ROUTER]    [SWITCH]    [VPN-GW]
          192.168.1.2  192.168.1.3  192.168.1.4
                |           |           |
        +-------+-------+   |      +----+----+
        |       |       |   |      |         |
    [SERVER1][SERVER2][DB] |  [REMOTE1][REMOTE2]
      .10      .11     .12 |    .20      .21
                            |
                    +-------+-------+
                    |       |       |
                [WORK1] [WORK2] [WORK3]
                  .30     .31     .32
        """

        self.console.print(f"[{self.secondary_color}]{network_art}[/{self.secondary_color}]")

    def show_help(self):
        """Show help menu"""
        help_text = f"""
[{self.primary_color}]╔════════════════════════════════════════════════════════════════════╗[/{self.primary_color}]
[{self.primary_color}]║                        AVAILABLE COMMANDS                          ║[/{self.primary_color}]
[{self.primary_color}]╚════════════════════════════════════════════════════════════════════╝[/{self.primary_color}]

[{self.secondary_color}]HACKING COMMANDS:[/{self.secondary_color}]
  [{self.primary_color}]/hack <target>[/{self.primary_color}]    - Execute fake hacking sequence on target
  [{self.primary_color}]/exploit[/{self.primary_color}]          - Compile and deploy fake exploit
  [{self.primary_color}]/network[/{self.primary_color}]          - Display network topology map
  [{self.primary_color}]/hexdump[/{self.primary_color}]          - Show random memory hex dump

[{self.secondary_color}]SYSTEM MONITORING:[/{self.secondary_color}]
  [{self.primary_color}]/status[/{self.primary_color}]           - Show real system statistics
  [{self.primary_color}]/processes[/{self.primary_color}]        - Display top running processes
  [{self.primary_color}]/scan[/{self.primary_color}]             - Scan open ports on local system

[{self.secondary_color}]VISUAL EFFECTS:[/{self.secondary_color}]
  [{self.primary_color}]/matrix[/{self.primary_color}]           - Enter the Matrix (falling characters)
  [{self.primary_color}]/glitch[/{self.primary_color}]           - Display glitch effect
  [{self.primary_color}]/boot[/{self.primary_color}]             - Show fake boot sequence

[{self.secondary_color}]GENERAL:[/{self.secondary_color}]
  [{self.primary_color}]/help[/{self.primary_color}]             - Show this help menu
  [{self.primary_color}]/clear[/{self.primary_color}]            - Clear screen
  [{self.primary_color}]/exit[/{self.primary_color}] or [{self.primary_color}]/quit[/{self.primary_color}]  - Exit terminal

[{self.warning_color}]Press CTRL+C at any time to interrupt[/{self.warning_color}]
        """
        self.console.print(help_text)

    def process_command(self, command: str):
        """Process user commands"""
        parts = command.strip().split()
        if not parts:
            return

        cmd = parts[0].lower()
        args = parts[1:] if len(parts) > 1 else []

        if cmd == '/hack':
            target = args[0] if args else random.choice(self.fake_targets)
            self.fake_hack_sequence(target)

        elif cmd == '/scan':
            self.scan_ports()

        elif cmd == '/matrix':
            duration = int(args[0]) if args and args[0].isdigit() else 10
            self.matrix_rain(duration)

        elif cmd == '/status':
            self.console.print()
            self.console.print(self.get_system_stats())
            self.console.print()

        elif cmd == '/processes':
            self.console.print()
            self.console.print(self.get_top_processes())
            self.console.print()

        elif cmd == '/hexdump':
            lines = int(args[0]) if args and args[0].isdigit() else 20
            self.show_hex_dump(lines)

        elif cmd == '/exploit':
            self.fake_compilation()

        elif cmd == '/network':
            self.show_network_map()

        elif cmd == '/boot':
            self.fake_boot_sequence()

        elif cmd == '/glitch':
            text = ' '.join(args) if args else "SYSTEM COMPROMISED"
            glitched = self.glitch_text(text)
            self.console.print(f"\n[{self.danger_color}]{glitched}[/{self.danger_color}]\n")

        elif cmd == '/help':
            self.show_help()

        elif cmd == '/clear':
            self.clear_screen()

        elif cmd in ['/exit', '/quit']:
            self.running = False
            self.console.print(f"\n[{self.danger_color}]>>> Closing secure connection...[/{self.danger_color}]")
            self.console.print(f"[{self.secondary_color}]>>> Wiping traces...[/{self.secondary_color}]")
            time.sleep(0.5)
            self.console.print(f"[{self.primary_color}]>>> Connection terminated.[/{self.primary_color}]\n")

        else:
            self.console.print(f"\n[{self.danger_color}]Unknown command: {cmd}[/{self.danger_color}]")
            self.console.print(f"[{self.secondary_color}]Type /help for available commands[/{self.secondary_color}]\n")

    def run(self):
        """Main application loop"""
        try:
            # Show boot sequence
            self.fake_boot_sequence()

            # Show banner
            self.show_banner()

            # Show help
            self.show_help()

            # Main loop
            while self.running:
                try:
                    # Prompt
                    self.console.print(f"\n[{self.danger_color}]root@mainframe[/{self.danger_color}]:[{self.primary_color}]~#[/{self.primary_color}] ", end="")
                    command = input()

                    if command.strip():
                        self.command_history.append(command)
                        self.process_command(command)

                except KeyboardInterrupt:
                    self.console.print(f"\n\n[{self.warning_color}]^C Interrupted[/{self.warning_color}]")
                    continue
                except EOFError:
                    break

        except Exception as e:
            self.console.print(f"\n[{self.danger_color}]ERROR: {str(e)}[/{self.danger_color}]\n")

        finally:
            self.console.print(f"\n[{self.primary_color}]Session ended.[/{self.primary_color}]\n")


def main():
    """Entry point"""
    terminal = HackerTerminal()
    terminal.run()


if __name__ == "__main__":
    main()
