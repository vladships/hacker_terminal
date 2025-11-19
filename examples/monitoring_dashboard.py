#!/usr/bin/env python3
"""
Example: Real-time monitoring dashboard
Shows how to use the real system monitoring features
"""

import sys
import time
sys.path.insert(0, '..')

from rich.console import Console
from rich.live import Live
from rich.table import Table
from rich.layout import Layout
from rich.panel import Panel
from rich import box
import psutil


def create_stats_table():
    """Create a table with current system stats"""
    table = Table(
        title="SYSTEM MONITOR",
        box=box.DOUBLE_EDGE,
        style="bright_green",
        title_style="bold bright_red"
    )

    table.add_column("Metric", style="green")
    table.add_column("Value", style="bright_green")
    table.add_column("Status", style="yellow")

    # CPU
    cpu = psutil.cpu_percent(interval=0.1)
    cpu_status = "🔥 HIGH" if cpu > 70 else "✓ OK"
    table.add_row("CPU Usage", f"{cpu:.1f}%", cpu_status)

    # Memory
    mem = psutil.virtual_memory()
    mem_status = "🔥 HIGH" if mem.percent > 80 else "✓ OK"
    table.add_row(
        "Memory",
        f"{mem.percent:.1f}% ({mem.used // (1024**3)}GB / {mem.total // (1024**3)}GB)",
        mem_status
    )

    # Disk
    disk = psutil.disk_usage('/')
    disk_status = "⚠ LOW" if disk.percent > 90 else "✓ OK"
    table.add_row(
        "Disk",
        f"{disk.percent:.1f}% ({disk.used // (1024**3)}GB / {disk.total // (1024**3)}GB)",
        disk_status
    )

    # Network
    net = psutil.net_io_counters()
    table.add_row("Network Sent", f"{net.bytes_sent // (1024**2)} MB", "✓ ACTIVE")
    table.add_row("Network Recv", f"{net.bytes_recv // (1024**2)} MB", "✓ ACTIVE")

    return table


def create_process_table():
    """Create table of top processes"""
    table = Table(
        title="TOP PROCESSES",
        box=box.ROUNDED,
        style="bright_green"
    )

    table.add_column("PID", style="green")
    table.add_column("Name", style="bright_green")
    table.add_column("CPU%", style="yellow")

    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent']):
        try:
            processes.append(proc.info)
        except:
            pass

    processes.sort(key=lambda x: x['cpu_percent'] or 0, reverse=True)

    for proc in processes[:5]:
        table.add_row(
            str(proc['pid']),
            proc['name'][:20],
            f"{proc['cpu_percent']:.1f}"
        )

    return table


def monitoring_dashboard(duration: int = 60):
    """Run live monitoring dashboard"""
    console = Console()

    console.print("\n[bold bright_green]Starting monitoring dashboard...[/bold bright_green]")
    console.print("[yellow]Press CTRL+C to stop[/yellow]\n")

    try:
        start_time = time.time()
        while time.time() - start_time < duration:
            # Clear screen
            console.clear()

            # Create layout
            layout = Layout()
            layout.split_column(
                Layout(name="stats"),
                Layout(name="processes")
            )

            layout["stats"].update(Panel(create_stats_table(), border_style="bright_green"))
            layout["processes"].update(Panel(create_process_table(), border_style="bright_green"))

            console.print(layout)
            time.sleep(2)

    except KeyboardInterrupt:
        console.print("\n[yellow]Monitoring stopped.[/yellow]\n")


if __name__ == "__main__":
    duration = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    monitoring_dashboard(duration)
