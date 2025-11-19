#!/usr/bin/env python3
"""
Enhanced Hollywood-Style Hacker Terminal
Full-featured version with all effects integrated
"""

import os
import sys
import time
import random
import threading
from datetime import datetime
from typing import Optional

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box
import psutil

# Import our custom modules
from effects import (
    MatrixRain, GlitchEffect, ProgressAnimations,
    NetworkAnimations, ASCIIArt
)
from sound_effects import SoundPlayer, TerminalBeep
from session_recorder import TerminalRecorder


class EnhancedHackerTerminal:
    """Enhanced hacker terminal with full effects"""

    def __init__(self, enable_sound: bool = False, enable_recording: bool = False):
        self.console = Console()
        self.running = True
        self.command_history = []

        # Color scheme
        self.primary_color = "bright_green"
        self.secondary_color = "green"
        self.danger_color = "bright_red"
        self.warning_color = "bright_yellow"

        # Effects
        self.glitch = GlitchEffect(self.console)
        self.progress_fx = ProgressAnimations(self.console)
        self.network_fx = NetworkAnimations(self.console)

        # Sound
        self.sound = SoundPlayer(enabled=enable_sound)
        self.beep = TerminalBeep()

        # Recording
        self.recorder = TerminalRecorder() if enable_recording else None
        self.recording = False

        # Fake data
        self.fake_ips = self._generate_fake_ips()
        self.fake_targets = [
            "mainframe.megacorp.com",
            "db-server-01.corp.local",
            "firewall-gw.company.net",
            "vpn-gateway.internal",
            "backup-server.private",
            "auth-server.secure.net"
        ]

    def _generate_fake_ips(self):
        """Generate fake IP addresses"""
        return [f"{random.randint(1, 255)}.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(1, 255)}"
                for _ in range(100)]

    def clear_screen(self):
        """Clear terminal"""
        os.system('clear' if os.name != 'nt' else 'cls')

    def typewriter(self, text: str, speed: float = 0.03):
        """Typewriter effect"""
        for char in text:
            self.console.print(char, end='', style=self.primary_color)
            time.sleep(speed)
        self.console.print()

    def show_banner(self):
        """Display main banner"""
        self.clear_screen()

        banner = """
╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║     ██╗  ██╗ █████╗  ██████╗██╗  ██╗███████╗██████╗                     ║
║     ██║  ██║██╔══██╗██╔════╝██║ ██╔╝██╔════╝██╔══██╗                    ║
║     ███████║███████║██║     █████╔╝ █████╗  ██████╔╝                    ║
║     ██╔══██║██╔══██║██║     ██╔═██╗ ██╔══╝  ██╔══██╗                    ║
║     ██║  ██║██║  ██║╚██████╗██║  ██╗███████╗██║  ██║                    ║
║     ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝                    ║
║                                                                           ║
║              T E R M I N A L   v3.1.4   [CLASSIFIED]                     ║
║                     "Access the Inaccessible"                            ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
        """

        self.console.print(banner, style=self.primary_color)
        self.beep.beep()

        self.console.print(f"\n[{self.danger_color}]⚠  WARNING: UNAUTHORIZED ACCESS IS PROHIBITED ⚠[/{self.danger_color}]\n")
        self.console.print(f"[{self.secondary_color}]System initialized: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}[/{self.secondary_color}]")
        self.console.print(f"[{self.secondary_color}]Secure connection established to MAINFRAME-ALPHA[/{self.secondary_color}]")
        self.console.print(f"[{self.secondary_color}]Encryption: AES-256 | Protocol: TLS 1.3[/{self.secondary_color}]\n")

    def boot_sequence(self):
        """Cinematic boot sequence"""
        self.clear_screen()

        sequences = [
            ("Initializing quantum encryption core...", 0.3),
            ("Loading neural network modules...", 0.4),
            ("Establishing satellite uplink...", 0.5),
            ("Bypassing NAT firewall...", 0.6),
            ("Synchronizing blockchain ledger...", 0.4),
            ("Activating proxy chain...", 0.3),
            ("Injecting rootkit payload...", 0.7),
            ("Establishing VPN tunnel...", 0.5),
            ("Loading exploit database...", 0.4),
            ("System online.", 0.3)
        ]

        for msg, delay in sequences:
            status = random.choice(["[OK]", "[✓]", "[DONE]"])
            self.console.print(f"[{self.secondary_color}]{msg}[/{self.secondary_color}] ", end='')
            time.sleep(delay)
            self.console.print(f"[{self.primary_color}]{status}[/{self.primary_color}]")

            if random.random() > 0.7:
                warning = random.choice([
                    "  Warning: Buffer overflow detected in module",
                    "  Warning: Deprecated SSL certificate",
                    "  Notice: Firewall bypass successful"
                ])
                self.console.print(f"[{self.warning_color}]{warning}[/{self.warning_color}]")

        time.sleep(1)

    def mega_hack_sequence(self, target: str):
        """Ultimate fake hacking sequence with all effects"""
        self.console.print(f"\n[{self.primary_color}]{'═'*75}[/{self.primary_color}]")
        self.console.print(f"[{self.danger_color} bold]INITIATING CYBER ATTACK ON: {target.upper()}[/{self.danger_color} bold]")
        self.console.print(f"[{self.primary_color}]{'═'*75}[/{self.primary_color}]\n")

        self.beep.beep_sequence(2, 0.1)

        # Phase 1: Network reconnaissance
        self.console.print(f"\n[{self.warning_color}]>>> PHASE 1: NETWORK RECONNAISSANCE[/{self.warning_color}]\n")
        self.typewriter("Scanning network topology...", 0.02)

        for _ in range(8):
            ip = random.choice(self.fake_ips)
            port = random.randint(1, 65535)
            service = random.choice(["SSH", "HTTP", "HTTPS", "FTP", "SMTP", "MySQL", "RDP"])
            self.console.print(f"[{self.secondary_color}]  {ip}:{port} - {service} [OPEN][/{self.secondary_color}]")
            time.sleep(0.1)

        # Phase 2: Vulnerability scan
        self.console.print(f"\n[{self.warning_color}]>>> PHASE 2: VULNERABILITY ANALYSIS[/{self.warning_color}]\n")

        vulnerabilities = [
            ("CVE-2024-1337", "SQL Injection", "CRITICAL"),
            ("CVE-2024-4242", "Buffer Overflow", "HIGH"),
            ("CVE-2023-9999", "XSS", "MEDIUM"),
            ("CVE-2024-7777", "Remote Code Execution", "CRITICAL")
        ]

        vuln_table = Table(box=box.ROUNDED, style=self.secondary_color)
        vuln_table.add_column("CVE", style=self.primary_color)
        vuln_table.add_column("Type", style=self.warning_color)
        vuln_table.add_column("Severity", style=self.danger_color)

        for cve, vtype, severity in vulnerabilities:
            vuln_table.add_row(cve, vtype, severity)

        self.console.print(vuln_table)
        time.sleep(1)

        # Phase 3: Exploitation
        self.console.print(f"\n[{self.warning_color}]>>> PHASE 3: EXPLOITATION[/{self.warning_color}]\n")
        self.progress_fx.fake_download("exploit_pack.tar.gz", 50)

        self.console.print(f"\n[{self.secondary_color}]Compiling exploit...[/{self.secondary_color}]")
        time.sleep(1)
        self.console.print(f"[{self.primary_color}]✓ Exploit ready: buffer_overflow.bin[/{self.primary_color}]")

        # Phase 4: Firewall bypass
        self.console.print(f"\n[{self.warning_color}]>>> PHASE 4: FIREWALL BYPASS[/{self.warning_color}]\n")

        from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn

        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
            console=self.console
        ) as progress:
            task = progress.add_task("[green]Exploiting packet fragmentation...", total=100)
            for i in range(100):
                progress.update(task, advance=1)
                time.sleep(0.02)

        self.console.print(f"[{self.primary_color}]✓ Firewall rules bypassed![/{self.primary_color}]")

        # Phase 5: Password cracking
        self.console.print(f"\n[{self.warning_color}]>>> PHASE 5: CREDENTIAL THEFT[/{self.warning_color}]")
        self.progress_fx.brute_force_animation("admin")

        # Phase 6: Privilege escalation
        self.console.print(f"[{self.warning_color}]>>> PHASE 6: PRIVILEGE ESCALATION[/{self.warning_color}]\n")

        privileges = ["user", "power_user", "administrator", "root", "SYSTEM"]
        for priv in privileges:
            self.console.print(f"[{self.secondary_color}]Escalating to: {priv}...[/{self.secondary_color}]")
            time.sleep(0.3)
            self.console.print(f"[{self.primary_color}]  ✓ {priv.upper()} access granted[/{self.primary_color}]")

        # Phase 7: Data exfiltration
        self.console.print(f"\n[{self.warning_color}]>>> PHASE 7: DATA EXFILTRATION[/{self.warning_color}]\n")

        files = [
            "database_dump.sql",
            "customer_records.csv",
            "financial_data.xlsx",
            "employee_credentials.txt",
            "private_keys.pem",
            "backup_2024.tar.gz",
            "confidential_documents.zip"
        ]

        for file in files:
            size = random.randint(10, 999)
            self.console.print(f"[{self.secondary_color}]Downloading: {file} ({size} MB)[/{self.secondary_color}]")
            time.sleep(0.15)

        # Success!
        time.sleep(0.5)
        self.console.print(f"\n{ASCIIArt.ACCESS_GRANTED}", style=self.danger_color)
        self.beep.beep_sequence(3, 0.15)

        self.console.print(f"\n[{self.primary_color}]ATTACK SUMMARY:[/{self.primary_color}]")
        self.console.print(f"[{self.secondary_color}]  • Target compromised: {target}[/{self.secondary_color}]")
        self.console.print(f"[{self.secondary_color}]  • Data exfiltrated: 3.7 GB[/{self.secondary_color}]")
        self.console.print(f"[{self.secondary_color}]  • Backdoor installed: YES[/{self.secondary_color}]")
        self.console.print(f"[{self.secondary_color}]  • Traces wiped: YES[/{self.secondary_color}]\n")

    def show_system_dashboard(self):
        """Show real-time system monitoring dashboard"""
        self.console.print(f"\n[{self.primary_color} bold]╔═══════════════════════════════════════════════════════════╗[/{self.primary_color} bold]")
        self.console.print(f"[{self.primary_color} bold]║            SYSTEM MONITORING DASHBOARD                   ║[/{self.primary_color} bold]")
        self.console.print(f"[{self.primary_color} bold]╚═══════════════════════════════════════════════════════════╝[/{self.primary_color} bold]\n")

        # System stats
        cpu_percent = psutil.cpu_percent(interval=0.5)
        mem = psutil.virtual_memory()
        disk = psutil.disk_usage('/')
        net_io = psutil.net_io_counters()

        # CPU
        cpu_bar = '█' * int(cpu_percent / 5) + '░' * (20 - int(cpu_percent / 5))
        cpu_color = self.danger_color if cpu_percent > 80 else self.warning_color if cpu_percent > 50 else self.primary_color
        self.console.print(f"[{self.secondary_color}]CPU Usage:[/{self.secondary_color}] [{cpu_color}]{cpu_bar}[/{cpu_color}] [{cpu_color}]{cpu_percent:.1f}%[/{cpu_color}]")

        # Memory
        mem_bar = '█' * int(mem.percent / 5) + '░' * (20 - int(mem.percent / 5))
        mem_color = self.danger_color if mem.percent > 80 else self.warning_color if mem.percent > 50 else self.primary_color
        self.console.print(f"[{self.secondary_color}]Memory:   [{self.secondary_color}] [{mem_color}]{mem_bar}[/{mem_color}] [{mem_color}]{mem.percent:.1f}%[/{mem_color}] ({mem.used // (1024**3)}GB / {mem.total // (1024**3)}GB)")

        # Disk
        disk_bar = '█' * int(disk.percent / 5) + '░' * (20 - int(disk.percent / 5))
        disk_color = self.danger_color if disk.percent > 90 else self.warning_color if disk.percent > 70 else self.primary_color
        self.console.print(f"[{self.secondary_color}]Disk:     [{self.secondary_color}] [{disk_color}]{disk_bar}[/{disk_color}] [{disk_color}]{disk.percent:.1f}%[/{disk_color}] ({disk.used // (1024**3)}GB / {disk.total // (1024**3)}GB)")

        # Network
        self.console.print(f"\n[{self.secondary_color}]Network I/O:[/{self.secondary_color}]")
        self.console.print(f"[{self.primary_color}]  ↑ Sent:     {net_io.bytes_sent // (1024**2):,} MB[/{self.primary_color}]")
        self.console.print(f"[{self.primary_color}]  ↓ Received: {net_io.bytes_recv // (1024**2):,} MB[/{self.primary_color}]")

        # Top processes
        self.console.print(f"\n[{self.secondary_color}]Top Processes:[/{self.secondary_color}]")

        processes = []
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent']):
            try:
                processes.append(proc.info)
            except:
                pass

        processes.sort(key=lambda x: x['cpu_percent'] or 0, reverse=True)

        for proc in processes[:5]:
            self.console.print(f"[{self.primary_color}]  {proc['pid']:5d} {proc['name'][:30]:30s} {proc['cpu_percent']:.1f}%[/{self.primary_color}]")

        self.console.print()

    def show_help(self):
        """Show help menu"""
        help_text = f"""
[{self.primary_color}]╔══════════════════════════════════════════════════════════════════╗[/{self.primary_color}]
[{self.primary_color}]║                    HACKER TERMINAL v3.1.4                       ║[/{self.primary_color}]
[{self.primary_color}]║                     COMMAND REFERENCE                            ║[/{self.primary_color}]
[{self.primary_color}]╚══════════════════════════════════════════════════════════════════╝[/{self.primary_color}]

[{self.danger_color}]ATTACK COMMANDS:[/{self.danger_color}]
  [{self.primary_color}]/hack <target>[/{self.primary_color}]      Execute full hacking sequence on target
  [{self.primary_color}]/quickhack[/{self.primary_color}]          Fast hack without details
  [{self.primary_color}]/exploit[/{self.primary_color}]            Compile and deploy exploit
  [{self.primary_color}]/sql[/{self.primary_color}]                SQL injection simulation
  [{self.primary_color}]/ddos <target>[/{self.primary_color}]      DDoS simulation (visual only!)

[{self.warning_color}]MONITORING:[/{self.warning_color}]
  [{self.primary_color}]/status[/{self.primary_color}]             Real system statistics dashboard
  [{self.primary_color}]/scan[/{self.primary_color}]               Scan open ports
  [{self.primary_color}]/netmap[/{self.primary_color}]             Display network topology

[{self.secondary_color}]VISUAL EFFECTS:[/{self.secondary_color}]
  [{self.primary_color}]/matrix [sec][/{self.primary_color}]       Matrix falling characters (default: 10s)
  [{self.primary_color}]/glitch <text>[/{self.primary_color}]      Glitch text effect
  [{self.primary_color}]/hexdump [lines][/{self.primary_color}]    Random memory hex dump
  [{self.primary_color}]/boot[/{self.primary_color}]               System boot sequence

[{self.primary_color}]SESSION:[/{self.primary_color}]
  [{self.primary_color}]/record[/{self.primary_color}]             Start/stop session recording
  [{self.primary_color}]/demo[/{self.primary_color}]               Run automated demo
  [{self.primary_color}]/help[/{self.primary_color}]               Show this help
  [{self.primary_color}]/clear[/{self.primary_color}]              Clear screen
  [{self.primary_color}]/exit[/{self.primary_color}] or [{self.primary_color}]/quit[/{self.primary_color}]     Exit terminal

[{self.warning_color}]TIP: Press CTRL+C to interrupt any operation[/{self.warning_color}]
        """
        self.console.print(help_text)

    def demo_mode(self):
        """Run automated demo"""
        self.console.print(f"\n[{self.primary_color}]>>> Starting automated demo...[/{self.primary_color}]\n")
        time.sleep(1)

        commands = [
            "/hack db-server-01.corp.local",
            "/status",
            "/scan"
        ]

        for cmd in commands:
            self.console.print(f"\n[{self.danger_color}]root@mainframe:~#[/{self.danger_color}] {cmd}\n")
            time.sleep(1)
            self.process_command(cmd)
            time.sleep(2)

        self.console.print(f"\n[{self.primary_color}]>>> Demo complete![/{self.primary_color}]\n")

    def process_command(self, command: str):
        """Process commands"""
        parts = command.strip().split()
        if not parts:
            return

        cmd = parts[0].lower()
        args = parts[1:] if len(parts) > 1 else []

        try:
            if cmd == '/hack':
                target = ' '.join(args) if args else random.choice(self.fake_targets)
                self.mega_hack_sequence(target)

            elif cmd == '/quickhack':
                target = ' '.join(args) if args else random.choice(self.fake_targets)
                self.console.print(f"\n[{self.primary_color}]>>> Hacking {target}...[/{self.primary_color}]")
                time.sleep(1)
                self.console.print(f"[{self.danger_color}]ACCESS GRANTED[/{self.danger_color}]\n")

            elif cmd == '/status':
                self.show_system_dashboard()

            elif cmd == '/scan':
                self.network_fx.port_scan_animation()

            elif cmd == '/netmap':
                self.console.print("\n")
                network_map = """
                        [INTERNET GATEWAY]
                               |
                    ┌──────────┴──────────┐
                    │                     │
                [FIREWALL]           [VPN-GW]
              192.168.1.1         192.168.1.4
                    │                     │
            ┌───────┴───────┐        ┌────┴────┐
            │               │        │         │
        [ROUTER]        [SWITCH]  [REMOTE] [REMOTE]
      192.168.1.2    192.168.1.3   .20      .21
            │               │
        ────┴───────────────┴────
            │       │       │
        [SERVER1][DB][SERVER2]
          .10    .12    .11
                """
                self.console.print(f"[{self.primary_color}]{network_map}[/{self.primary_color}]")

            elif cmd == '/matrix':
                duration = int(args[0]) if args and args[0].isdigit() else 10
                matrix = MatrixRain(self.console)
                matrix.run(duration)

            elif cmd == '/glitch':
                text = ' '.join(args) if args else "SYSTEM COMPROMISED"
                self.glitch.glitch_animation(text)

            elif cmd == '/hexdump':
                lines = int(args[0]) if args and args[0].isdigit() else 20
                self.console.print(f"\n[{self.secondary_color}]Memory dump:[/{self.secondary_color}]\n")
                for i in range(lines):
                    addr = f"{i * 16:08x}"
                    hex_bytes = ' '.join(f"{random.randint(0, 255):02x}" for _ in range(16))
                    ascii_chars = ''.join(random.choice('abcdefghijklmnopqrstuvwxyz0123456789.') for _ in range(16))
                    self.console.print(f"[{self.secondary_color}]{addr}[/{self.secondary_color}]  [{self.primary_color}]{hex_bytes}[/{self.primary_color}]  [{self.warning_color}]{ascii_chars}[/{self.warning_color}]")
                    time.sleep(0.05)
                self.console.print()

            elif cmd == '/exploit':
                self.progress_fx.fake_download("exploit_kit.tar.gz", 25)

            elif cmd == '/sql':
                self.progress_fx.sql_injection()

            elif cmd == '/ddos':
                target = ' '.join(args) if args else "target.com"
                self.network_fx.ddos_simulation(target)

            elif cmd == '/boot':
                self.boot_sequence()

            elif cmd == '/record':
                if not self.recorder:
                    self.console.print(f"\n[{self.danger_color}]Recording not enabled. Restart with --record flag.[/{self.danger_color}]\n")
                elif not self.recording:
                    self.recorder.start_recording()
                    self.recording = True
                else:
                    self.recorder.stop_recording()
                    self.recording = False

            elif cmd == '/demo':
                self.demo_mode()

            elif cmd == '/help':
                self.show_help()

            elif cmd == '/clear':
                self.clear_screen()

            elif cmd in ['/exit', '/quit']:
                self.running = False
                self.console.print(f"\n[{self.danger_color}]>>> Terminating secure connection...[/{self.danger_color}]")
                self.console.print(f"[{self.secondary_color}]>>> Wiping access logs...[/{self.secondary_color}]")
                self.console.print(f"[{self.secondary_color}]>>> Removing backdoors...[/{self.secondary_color}]")
                time.sleep(0.5)
                self.console.print(f"[{self.primary_color}]>>> Connection closed.[/{self.primary_color}]\n")

            else:
                self.console.print(f"\n[{self.danger_color}]ERROR: Unknown command '{cmd}'[/{self.danger_color}]")
                self.console.print(f"[{self.secondary_color}]Type /help for available commands[/{self.secondary_color}]\n")

        except KeyboardInterrupt:
            self.console.print(f"\n[{self.warning_color}]^C Operation interrupted[/{self.warning_color}]\n")

    def run(self):
        """Main loop"""
        try:
            # Boot
            self.boot_sequence()
            time.sleep(1)

            # Banner
            self.show_banner()
            time.sleep(1)

            # Help
            self.show_help()

            # Main loop
            while self.running:
                try:
                    self.console.print(f"\n[{self.danger_color}]root@mainframe[/{self.danger_color}]:[{self.primary_color}]~#[/{self.primary_color}] ", end="")
                    command = input()

                    if command.strip():
                        self.command_history.append(command)

                        if self.recorder and self.recording:
                            self.recorder.record_input(command)

                        self.process_command(command)

                except KeyboardInterrupt:
                    self.console.print(f"\n[{self.warning_color}]^C[/{self.warning_color}]")
                    continue
                except EOFError:
                    break

        except Exception as e:
            self.console.print(f"\n[{self.danger_color}]FATAL ERROR: {str(e)}[/{self.danger_color}]\n")

        finally:
            if self.recorder and self.recording:
                self.recorder.stop_recording()

            self.console.print(f"\n[{self.primary_color}]Session terminated.[/{self.primary_color}]\n")


def main():
    """Entry point"""
    import argparse

    parser = argparse.ArgumentParser(description='Hollywood-Style Hacker Terminal')
    parser.add_argument('--sound', action='store_true', help='Enable sound effects')
    parser.add_argument('--record', action='store_true', help='Enable session recording')
    parser.add_argument('--demo', action='store_true', help='Run demo mode')

    args = parser.parse_args()

    terminal = EnhancedHackerTerminal(
        enable_sound=args.sound,
        enable_recording=args.record
    )

    if args.demo:
        terminal.boot_sequence()
        terminal.show_banner()
        terminal.demo_mode()
    else:
        terminal.run()


if __name__ == "__main__":
    main()
