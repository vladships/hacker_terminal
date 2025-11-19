#!/usr/bin/env python3
"""
Session recording module
Records terminal sessions to various formats
"""

import os
import time
import json
from datetime import datetime
from typing import List, Dict, Any, Optional


class TerminalRecorder:
    """Record terminal sessions"""

    def __init__(self, output_dir: str = "./recordings"):
        self.output_dir = output_dir
        self.recording = False
        self.events = []
        self.start_time = None
        self.session_name = None

        # Create output directory
        os.makedirs(output_dir, exist_ok=True)

    def start_recording(self, session_name: Optional[str] = None):
        """Start recording session"""
        if self.recording:
            return

        self.recording = True
        self.start_time = time.time()
        self.session_name = session_name or f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        self.events = []

        print(f"[Recording started: {self.session_name}]")

    def record_event(self, event_type: str, data: Any):
        """Record an event"""
        if not self.recording:
            return

        timestamp = time.time() - self.start_time
        self.events.append({
            'timestamp': timestamp,
            'type': event_type,
            'data': data
        })

    def record_output(self, text: str):
        """Record terminal output"""
        self.record_event('output', text)

    def record_input(self, text: str):
        """Record user input"""
        self.record_event('input', text)

    def stop_recording(self):
        """Stop recording and save"""
        if not self.recording:
            return

        self.recording = False

        # Save to JSON format
        self._save_json()

        # Try to export to other formats
        self._save_asciicast()

        print(f"[Recording stopped: {self.session_name}]")
        print(f"[Saved to: {self.output_dir}/{self.session_name}]")

    def _save_json(self):
        """Save recording to JSON"""
        output_file = os.path.join(self.output_dir, f"{self.session_name}.json")

        data = {
            'version': 1,
            'session_name': self.session_name,
            'start_time': self.start_time,
            'duration': time.time() - self.start_time,
            'events': self.events
        }

        with open(output_file, 'w') as f:
            json.dump(data, f, indent=2)

    def _save_asciicast(self):
        """Save in asciicast v2 format (compatible with asciinema)"""
        output_file = os.path.join(self.output_dir, f"{self.session_name}.cast")

        try:
            # Write header
            with open(output_file, 'w') as f:
                # Header
                header = {
                    "version": 2,
                    "width": 80,
                    "height": 24,
                    "timestamp": int(self.start_time),
                    "env": {
                        "SHELL": "/bin/bash",
                        "TERM": "xterm-256color"
                    }
                }
                f.write(json.dumps(header) + '\n')

                # Events
                for event in self.events:
                    if event['type'] == 'output':
                        asciicast_event = [
                            event['timestamp'],
                            'o',
                            event['data']
                        ]
                        f.write(json.dumps(asciicast_event) + '\n')

        except Exception as e:
            print(f"Warning: Could not save asciicast format: {e}")

    def export_to_html(self):
        """Export recording to HTML"""
        output_file = os.path.join(self.output_dir, f"{self.session_name}.html")

        html_template = """
<!DOCTYPE html>
<html>
<head>
    <title>{session_name}</title>
    <style>
        body {{
            background-color: #000;
            color: #0f0;
            font-family: 'Courier New', monospace;
            padding: 20px;
        }}
        .terminal {{
            background-color: #000;
            border: 2px solid #0f0;
            padding: 20px;
            white-space: pre-wrap;
            font-size: 14px;
        }}
        .input {{
            color: #0ff;
        }}
    </style>
</head>
<body>
    <h1>Terminal Recording: {session_name}</h1>
    <div class="terminal" id="terminal"></div>

    <script>
        const events = {events};

        let terminal = document.getElementById('terminal');
        let currentIndex = 0;

        function playEvent() {{
            if (currentIndex >= events.length) return;

            const event = events[currentIndex];
            const div = document.createElement('div');

            if (event.type === 'input') {{
                div.className = 'input';
                div.textContent = '> ' + event.data;
            }} else {{
                div.textContent = event.data;
            }}

            terminal.appendChild(div);
            terminal.scrollTop = terminal.scrollHeight;

            currentIndex++;

            if (currentIndex < events.length) {{
                const nextDelay = (events[currentIndex].timestamp - event.timestamp) * 1000;
                setTimeout(playEvent, nextDelay);
            }}
        }}

        // Start playback
        setTimeout(playEvent, 1000);
    </script>
</body>
</html>
        """

        html_content = html_template.format(
            session_name=self.session_name,
            events=json.dumps(self.events)
        )

        with open(output_file, 'w') as f:
            f.write(html_content)

        print(f"[HTML export saved: {output_file}]")


class ScreenshotCapture:
    """Capture terminal screenshots"""

    def __init__(self, output_dir: str = "./screenshots"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)

    def capture(self, console_output: str, name: Optional[str] = None):
        """Capture a screenshot"""
        name = name or f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        output_file = os.path.join(self.output_dir, f"{name}.txt")

        with open(output_file, 'w') as f:
            f.write(console_output)

        print(f"[Screenshot saved: {output_file}]")


# Optional: Video export using asciinema
def export_to_gif(cast_file: str, output_file: str):
    """
    Export asciicast to GIF (requires asciinema and agg/asciicast2gif)

    Usage:
        # First install tools:
        # pip install asciinema
        # npm install -g asciicast2gif

        export_to_gif('session.cast', 'session.gif')
    """
    try:
        import subprocess
        subprocess.run(['asciicast2gif', cast_file, output_file], check=True)
        print(f"[GIF exported: {output_file}]")
    except Exception as e:
        print(f"Error exporting to GIF: {e}")
        print("Install asciicast2gif: npm install -g asciicast2gif")
