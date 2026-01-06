📡 System Info & Geolocation Extractor (Interactive TUI)

An interactive Terminal User Interface (TUI) tool for performing basic system fingerprinting, DNS resolution, and IP geolocation enrichment.
Built in Python to demonstrate host footprinting, OSINT enrichment, and recon workflows commonly seen in cybersecurity operations.

⚠️ This project is intended for educational and defensive security purposes only.
Only run against systems and targets you own or have explicit permission to analyze.

🚀 Features

🖥️ Local System Fingerprinting

OS, architecture, hostname

Hardware UUID & MAC address

🌍 Public IP & Geolocation Intelligence

ISP, region, country, timezone

📡 Remote Target Support

Scan a remote IP address

Scan a DNS name (e.g. example.com)

🔍 DNS Resolution

Resolve domains to A records

Pivot from domain → IP intel

🧭 Interactive TUI

Menu-driven workflow

Rich tables and status indicators

📤 Flexible Output Handling

Save results locally as JSON

Send results to a remote system via netcat

Discard results (no artifacts)

🧠 Why This Project Matters

This tool mirrors early-stage reconnaissance and triage techniques used in:

SOC investigations

Incident response

Malware analysis & sandboxing

Threat intelligence enrichment

Red / Blue team labs

It demonstrates:

Understanding of what information systems leak by default

Awareness of local vs remote data collection constraints

Practical Linux + Python tooling skills

Safe, operator-style handling of collected data

📂 Project Structure
system-info-extractor/
├── system_info_tui.py
├── requirements.txt
└── README.md

🧰 Requirements

Python 3.9+

Linux, macOS, or Windows (Linux preferred)

Python Libraries

requests

getmac

rich

🐧 Installation (Arch Linux – Recommended)

Arch users should avoid sudo pip and use a virtual environment.

sudo pacman -S python python-pip

python -m venv venv
source venv/bin/activate

pip install -r requirements.txt

▶️ Usage

Run the tool:

python3 system_info_tui.py


You will be presented with an interactive menu:

[1] Scan local system
[2] Scan remote IP
[3] Scan DNS / Domain
[4] Exit

Example: DNS Target
Enter domain: example.com


The tool will:

Resolve the domain to IP(s)

Display DNS results

Enrich one IP with geolocation & ISP data

📤 Output Options

After each scan, choose how to handle the data:

[1] Save results locally (JSON)
[2] Send results to remote host (netcat)
[3] Discard

Netcat Example

On the receiving machine:

nc -lvnp 4444 > received.json


From the tool:

Remote host IP: 192.168.1.10
Remote port: 4444

🔐 Security & Ethics

No data is saved automatically

No persistence or background execution

No scanning beyond DNS resolution & public IP enrichment

Designed for learning and defensive analysis

Use responsibly.

🧪 Future Enhancements

Multiple IP selection for DNS targets

ASN / WHOIS enrichment

VPN / TOR detection

Historical scan comparison

argparse support for automation

Packaging as a standalone CLI tool

Logging + timeline mode
