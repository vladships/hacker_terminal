# 🎬 Hollywood Hacker Terminal

A cinematic, Hollywood-style hacker terminal interface that combines **fake hacking sequences** with **real system monitoring**. Perfect for demonstrations, presentations, streaming, or just having fun!

![Version](https://img.shields.io/badge/version-3.1.4-green.svg)
![Python](https://img.shields.io/badge/python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## ✨ Features

### 🎭 Fake Hacking Effects
- **Epic hacking sequences** with progress bars and animations
- **Fake firewall bypass** with realistic progress
- **Password cracking** simulations with brute force animation
- **SQL injection** demonstrations
- **DDoS attack** visualizations (purely cosmetic!)
- **Network scanning** with fake targets
- **Data exfiltration** sequences
- **Matrix falling characters** effect
- **Glitch effects** and corrupted text
- **Memory hex dumps** with random data

### 📊 Real System Monitoring
- **Live CPU usage** with visual bars
- **RAM usage** and memory statistics
- **Disk usage** across partitions
- **Network traffic** (sent/received data)
- **Running processes** with PID and CPU%
- **Open ports scanning** on local system
- **Top processes** sorted by resource usage

### 🎨 Visual Effects
- **Matrix rain** - Falling green characters
- **Glitch animations** - Text corruption effects
- **Typewriter effects** - Character-by-character output
- **Progress bars** - For attacks and downloads
- **Color-coded output** - Green-on-black aesthetic
- **ASCII art** - Banners and warnings
- **Boot sequences** - Cinematic system initialization

### 🔊 Audio (Optional)
- Terminal beeps and alerts
- Sound effects support via pygame
- Custom audio feedback

### 📹 Session Recording
- Record terminal sessions
- Export to JSON format
- Compatible with asciicast v2
- HTML export for playback
- Convert to GIF (with external tools)

## 🚀 Installation

### Requirements
- Python 3.7+
- Linux/macOS/Windows (with some limitations)
- Terminal with 256-color support

### Quick Install

```bash
# Clone the repository
git clone https://github.com/yourusername/hacker_terminal.git
cd hacker_terminal

# Install dependencies
pip install -r requirements.txt

# Run the terminal
python enhanced_terminal.py
```

### Manual Installation

```bash
pip install rich psutil python-nmap asciimatics pyfiglet pygame
```

## 🎮 Usage

### Basic Usage

```bash
# Standard mode
python enhanced_terminal.py

# With sound effects
python enhanced_terminal.py --sound

# With session recording
python enhanced_terminal.py --record

# Demo mode (automated)
python enhanced_terminal.py --demo
```

### Available Commands

#### 🎯 Attack Commands
```
/hack <target>          - Execute full hacking sequence on target
/quickhack              - Fast hack without details
/exploit                - Compile and deploy exploit
/sql                    - SQL injection simulation
/ddos <target>          - DDoS simulation (visual only!)
```

#### 📊 Monitoring Commands
```
/status                 - Real system statistics dashboard
/scan                   - Scan open ports on local system
/netmap                 - Display network topology map
```

#### 🎨 Visual Effects
```
/matrix [seconds]       - Matrix falling characters (default: 10s)
/glitch <text>          - Apply glitch effect to text
/hexdump [lines]        - Display random memory hex dump
/boot                   - Show system boot sequence
```

#### 💾 Session Commands
```
/record                 - Start/stop session recording
/demo                   - Run automated demonstration
/help                   - Show help menu
/clear                  - Clear screen
/exit or /quit          - Exit terminal
```

## 📸 Screenshots

### Main Interface
```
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
╚═══════════════════════════════════════════════════════════════════════════╝
```

## 🎯 Use Cases

- **Presentations** - Impress your audience with Hollywood-style demos
- **Streaming** - Add excitement to coding streams
- **Education** - Teach cybersecurity concepts visually
- **Entertainment** - Just have fun looking like a movie hacker!
- **Screenshots/Videos** - Create authentic-looking hacker content
- **Pranks** - (Harmless) pranks on friends
- **System Monitoring** - Actually useful real-time stats

## 🛡️ Security Note

**IMPORTANT:** This is a **visual effects tool** for entertainment and educational purposes only!

- All "hacking" sequences are **completely fake**
- No actual hacking, cracking, or unauthorized access is performed
- The DDoS command is **purely visual** - no network attacks are made
- Real system monitoring only reads local system statistics
- Port scanning only checks YOUR local system

**DO NOT** use this tool:
- To attempt actual unauthorized access
- To perform real attacks on systems
- To circumvent security measures
- For any illegal activities

Use responsibly and ethically!

## 🎬 Demo Mode

Run an automated demonstration:

```bash
python enhanced_terminal.py --demo
```

This will automatically:
1. Show boot sequence
2. Execute a fake hack
3. Display system stats
4. Perform port scan

## 📹 Recording Sessions

### Start Recording
```bash
python enhanced_terminal.py --record
```

Then use `/record` command to start/stop recording during the session.

### Export Formats

**JSON Format:**
- Located in `./recordings/session_name.json`
- Contains all events with timestamps

**Asciicast Format:**
- Located in `./recordings/session_name.cast`
- Compatible with asciinema player
- Can be played back with: `asciinema play session.cast`

**HTML Format:**
- Self-contained HTML file
- Auto-plays the session
- No dependencies required

### Convert to GIF

```bash
# Install asciicast2gif
npm install -g asciicast2gif

# Convert
asciicast2gif recordings/session_name.cast recordings/session_name.gif
```

## 🎨 Customization

### Colors
Edit the color scheme in `enhanced_terminal.py`:

```python
self.primary_color = "bright_green"    # Main text color
self.secondary_color = "green"         # Secondary text
self.danger_color = "bright_red"       # Warnings/alerts
self.warning_color = "bright_yellow"   # Cautions
```

### Add Custom Commands

```python
def process_command(self, command: str):
    # Add your command here
    if cmd == '/mycmd':
        # Your code
        pass
```

### Custom Targets
Edit fake targets in `enhanced_terminal.py`:

```python
self.fake_targets = [
    "your-target-1.com",
    "your-target-2.local",
    # ...
]
```

## 🐛 Troubleshooting

### "ModuleNotFoundError: No module named 'rich'"
```bash
pip install -r requirements.txt
```

### Colors not displaying correctly
- Ensure your terminal supports 256 colors
- Try a different terminal emulator (iTerm2, Terminator, Windows Terminal)

### Port scanning not working
- Requires root/admin privileges on some systems
- Run with `sudo` on Linux/macOS if needed

### Sound not working
```bash
pip install pygame
```

## 🔧 Advanced Usage

### Custom Boot Sequence
Edit the `boot_sequence()` function to customize startup messages.

### Add Your Own ASCII Art
Add to `effects.py`:

```python
class ASCIIArt:
    YOUR_ART = """
    Your ASCII art here
    """
```

### Integration
Import as a module:

```python
from enhanced_terminal import EnhancedHackerTerminal

terminal = EnhancedHackerTerminal()
terminal.mega_hack_sequence("target.com")
```

## 📚 Project Structure

```
hacker_terminal/
├── enhanced_terminal.py      # Main enhanced application
├── hacker_terminal.py         # Basic version
├── effects.py                 # Visual effects module
├── sound_effects.py           # Audio effects
├── session_recorder.py        # Recording functionality
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## 🤝 Contributing

Contributions welcome! Areas for improvement:

- More visual effects
- Additional fake hacking sequences
- Better sound effects
- More system monitoring features
- Network visualization
- Custom themes
- Plugin system

## 📄 License

MIT License - feel free to use for any purpose!

## ⚠️ Disclaimer

This software is provided for **entertainment and educational purposes only**. The authors are not responsible for any misuse or damage caused by this software. All "hacking" features are simulated and do not perform actual attacks or unauthorized access.

## 🎉 Credits

Built with:
- [Rich](https://github.com/Textualize/rich) - Beautiful terminal formatting
- [psutil](https://github.com/giampaolo/psutil) - System monitoring
- [pygame](https://www.pygame.org/) - Sound effects
- Inspired by every hacker movie ever made 🎬

## 📞 Support

- Report bugs via GitHub Issues
- Star the repo if you like it! ⭐
- Share your screenshots/videos!

---

**Made with ❤️ for everyone who wants to feel like a movie hacker**

```
    "In movies, hacking looks cool. Now it can in real life too!"
                                                    - Every Dev Ever
```
