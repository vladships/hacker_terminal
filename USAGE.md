# Usage Guide

## Quick Start

### 1. Installation
```bash
./setup.sh
```

### 2. Run the Terminal
```bash
# Enhanced version (recommended)
python3 enhanced_terminal.py

# Basic version
python3 hacker_terminal.py

# Quick demo
python3 quick_demo.py
```

## Command Reference

### Attack Commands

#### `/hack <target>`
Execute a full Hollywood-style hacking sequence on a target.

**Example:**
```
/hack mainframe.corp.com
```

**What it does:**
- Network reconnaissance with fake IP scanning
- Vulnerability detection
- Firewall bypass simulation
- Password cracking animation
- Privilege escalation
- Data exfiltration
- Shows "ACCESS GRANTED" message

#### `/quickhack [target]`
Fast hack without all the details. Great for quick demos.

#### `/exploit`
Simulate compiling and deploying an exploit with fake compilation output.

#### `/sql`
SQL injection attack simulation with payload attempts.

#### `/ddos <target>`
Visual DDoS attack simulation (HARMLESS - no actual network traffic!).

### Monitoring Commands

#### `/status`
Display real system statistics dashboard including:
- CPU usage with visual bar
- Memory (RAM) usage
- Disk space
- Network I/O statistics
- Top 5 processes by CPU

#### `/scan`
Scan for open ports on the local system. Shows:
- Port number
- Status (LISTENING)
- Process name

#### `/netmap`
Display fake network topology map in ASCII art.

### Visual Effects

#### `/matrix [seconds]`
Enter the Matrix! Shows falling green characters effect.

**Default:** 10 seconds

**Example:**
```
/matrix 30
```

#### `/glitch <text>`
Apply glitch/corruption effect to text.

**Example:**
```
/glitch SYSTEM COMPROMISED
```

#### `/hexdump [lines]`
Display random memory hex dump.

**Default:** 20 lines

**Example:**
```
/hexdump 50
```

#### `/boot`
Show fake system boot sequence with initialization messages.

### Session Commands

#### `/record`
Start or stop session recording. Creates files in `./recordings/`:
- `.json` - Event log
- `.cast` - Asciicast format
- Can be exported to HTML/GIF

#### `/demo`
Run automated demonstration showing key features.

#### `/help`
Display full command reference.

#### `/clear`
Clear the screen.

#### `/exit` or `/quit`
Exit the terminal gracefully.

## Command-line Options

### Enhanced Terminal

```bash
python3 enhanced_terminal.py [OPTIONS]
```

**Options:**
- `--sound` - Enable sound effects (requires pygame)
- `--record` - Enable session recording
- `--demo` - Run automated demo mode

**Examples:**
```bash
# With sound effects
python3 enhanced_terminal.py --sound

# With recording
python3 enhanced_terminal.py --record

# Demo mode
python3 enhanced_terminal.py --demo

# All options
python3 enhanced_terminal.py --sound --record
```

## Usage Scenarios

### 1. Presentation/Demo
Perfect for showing off "hacking" in presentations:

```bash
python3 enhanced_terminal.py --demo
```

Or manually:
```
/boot
/hack database.company.com
/status
/matrix 10
```

### 2. Streaming/Recording
For content creation:

```bash
python3 enhanced_terminal.py --record
```

Then use:
```
/boot
/hack target.com
/record  # Stop recording
```

Export to GIF:
```bash
asciicast2gif recordings/session_XXXXXX.cast output.gif
```

### 3. System Monitoring
Use for actual system monitoring:

```
/status
/scan
```

Or use the monitoring example:
```bash
python3 examples/monitoring_dashboard.py 60
```

### 4. Screensaver
Matrix screensaver:

```bash
python3 examples/matrix_screensaver.py 300
```

## Tips & Tricks

### Custom Hacks
Create your own hacking sequences by modifying `custom_hack.py`:

```python
from enhanced_terminal import EnhancedHackerTerminal

terminal = EnhancedHackerTerminal()
terminal.mega_hack_sequence("your-target.com")
```

### Automate Commands
Create a script with commands:

```bash
#!/bin/bash
echo "/boot" | python3 enhanced_terminal.py
echo "/hack target.com" | python3 enhanced_terminal.py
```

### Color Customization
Edit colors in `enhanced_terminal.py`:

```python
self.primary_color = "bright_cyan"    # Change from green
self.danger_color = "bright_magenta"  # Change alerts
```

### Recording Tips
1. Start with `/boot` for dramatic effect
2. Use `/hack` for main sequence
3. Show `/status` for real data
4. End with `/matrix` for style points
5. Stop recording with `/record`

### Performance
- Matrix effect works best in large terminals (80x24 minimum)
- For smoother animations, use terminals with good rendering
- Recommended: iTerm2 (macOS), Terminator (Linux), Windows Terminal

## Keyboard Shortcuts

- `CTRL+C` - Interrupt current operation (returns to prompt)
- `CTRL+D` - Exit terminal
- `CTRL+L` - Clear screen (or use `/clear`)

## Examples Directory

Check out `examples/` for:
- `custom_hack.py` - Create custom hacking sequences
- `monitoring_dashboard.py` - Real-time system monitoring
- `matrix_screensaver.py` - Matrix effect screensaver

Run any example:
```bash
cd examples
python3 custom_hack.py example.com
python3 monitoring_dashboard.py 60
python3 matrix_screensaver.py 120
```

## Troubleshooting

### Commands not working?
- Make sure you include the `/` prefix: `/hack` not `hack`
- Check spelling: `/help` to see all commands

### Visual glitches?
- Ensure terminal supports 256 colors
- Try a different terminal emulator
- Resize terminal window

### Recording not working?
- Start with `--record` flag
- Use `/record` to toggle recording
- Check `./recordings/` directory

### System stats showing 0%?
- Some stats need time to collect
- Try `/status` again after a few seconds

## Best Practices

1. **Start with boot sequence** - Sets the mood
2. **Use real targets** - Makes demos more authentic
3. **Mix fake and real** - Combine `/hack` with `/status`
4. **Record sessions** - For repeatability
5. **Practice first** - Try commands before live demos

## Getting Help

- Type `/help` in the terminal
- Read `README.md` for full documentation
- Check examples in `examples/` directory
- Run tests with `python3 test_basic.py`

---

**Remember:** This is entertainment software. All "hacking" is simulated!
