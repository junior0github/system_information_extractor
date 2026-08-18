# System Info & Geolocation Extractor (Interactive TUI)

An interactive Terminal User Interface (TUI) written in Python for basic system fingerprinting, DNS resolution, and IP geolocation enrichment. The tool is intended for learning, defensive security, and reconnaissance workflows (OSINT). Only use it on systems and targets you own or have explicit permission to analyze.

## What it does

- Collect local system information (OS, architecture, hostname, MAC, hardware UUID where available).
- Discover the public IP and basic geolocation/ISP data for the local host.
- Resolve DNS names to A records and pivot from domain → IP.
- Enrich an IP address with public geolocation and ISP information.
- Present results in an interactive, menu-driven TUI with readable tables and status indicators.
- Export options: save results as JSON, send results over the network using netcat, or discard.

## Features

- Local system fingerprinting
- Public IP detection and geolocation (ISP, region, country, timezone)
- DNS resolution (A records) and IP enrichment
- Interactive menu-driven TUI (no GUI)
- Flexible output handling (JSON save, netcat send, or discard)

## Requirements

- Python 3.9 or newer
- Platform: Linux, macOS, or Windows (Linux recommended)

Python dependencies (listed in requirements.txt):
- requests
- getmac
- rich

## Installation

1. Clone the repository:

   git clone https://github.com/junior0github/system_information_extractor.git
   cd system_information_extractor

2. Create and activate a virtual environment (recommended):

   python -m venv venv
   # Linux / macOS
   source venv/bin/activate
   # Windows (PowerShell)
   .\venv\Scripts\Activate.ps1

3. Install dependencies:

   pip install -r requirements.txt

## Usage

Run the TUI:

   python3 system_info_tui.py

You will see a menu similar to:

   [1] Scan local system
   [2] Scan remote IP
   [3] Scan DNS / Domain
   [4] Exit

Examples:

- Scan local system
  - Select option 1 to collect local OS, hostname, MAC, and public IP geolocation.

- Scan DNS / Domain
  - Select option 3 and enter a domain (for example: example.com).
  - The tool will resolve the domain to its A record(s), display DNS results, and offer to enrich one selected IP with geolocation and ISP data.

- Scan remote IP
  - Select option 2 and enter an IPv4 address to enrich it with public geolocation/ISP information.

## Output handling

After each scan you'll be asked how to handle the results:

1. Save results locally (JSON)
2. Send results to a remote host (netcat)
3. Discard (do not save or transmit)

Netcat example (receiving machine):

   nc -lvnp 4444 > received.json

From the tool, provide the receiving host IP and port (for example: 192.168.1.10:4444).

## Security & Ethics

- This tool is for educational and defensive use only. Do not run it against systems you do not own or do not have explicit permission to test.
- No data is saved automatically — saving is always a manual choice in the TUI.
- The tool performs only DNS resolution and public IP enrichment; it does not run intrusive network scans or persistence mechanisms.

## Development & Roadmap

Planned improvements:
- Select multiple IPs for enrichment from DNS results
- ASN / WHOIS enrichment
- VPN / TOR detection
- Historical scan comparison and logging
- argparse support for non-interactive automation
- Packaging as a standalone CLI tool

Contributions and suggestions are welcome — open an issue or a pull request.

## License

This project is licensed under the MIT License. See the LICENSE file in the repository root for the full text.

Copyright (c) 2026 junior0github

You are free to use, modify, and distribute this project for learning and ethical purposes. Please do not use it for unauthorized or malicious activities — only run scans and collection against systems you own or have explicit permission to test.
