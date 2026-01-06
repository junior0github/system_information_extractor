import platform
import uuid
import socket
import json
import sys
import requests
from getmac import get_mac_address

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt
from rich import box

console = Console()

# -------------------------------
# Recon Functions
# -------------------------------

def get_local_system_info():
    return {
        "OS": platform.system(),
        "OS Version": platform.version(),
        "OS Release": platform.release(),
        "Architecture": platform.machine(),
        "Processor": platform.processor(),
        "Hostname": platform.node(),
        "Machine UUID": hex(uuid.getnode()),
        "MAC Address": get_mac_address()
    }

def resolve_domain(domain):
    try:
        hostname, aliases, ips = socket.gethostbyname_ex(domain)
        return {
            "Domain": hostname,
            "Aliases": aliases,
            "Resolved IPs": ips
        }
    except socket.gaierror as e:
        return {"Error": str(e)}

def get_ip_info(target):
    try:
        url = f"https://ipinfo.io/{target}/json"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()

        return {
            "IP": data.get("ip"),
            "ISP": data.get("org"),
            "City": data.get("city"),
            "Region": data.get("region"),
            "Country": data.get("country"),
            "Location": data.get("loc"),
            "Timezone": data.get("timezone")
        }

    except requests.RequestException as e:
        return {"Error": str(e)}

# -------------------------------
# UI Helpers
# -------------------------------

def render_table(title, data):
    table = Table(
        title=title,
        box=box.ROUNDED,
        header_style="bold cyan",
        show_lines=True
    )
    table.add_column("Field", style="bold white")
    table.add_column("Value", style="green")

    for k, v in data.items():
        table.add_row(k, str(v))

    return table

def banner():
    console.clear()
    console.print(
        Panel(
            "[bold cyan]📡 System Info & Geolocation Extractor[/bold cyan]\n"
            "[white]Interactive Recon TUI[/white]",
            box=box.DOUBLE,
            border_style="cyan"
        )
    )

# -------------------------------
# Menu Logic
# -------------------------------

def main_menu():
    console.print("\n[bold]Select Target:[/bold]")
    console.print("[cyan][1][/cyan] Scan local system")
    console.print("[cyan][2][/cyan] Scan remote IP")
    console.print("[cyan][3][/cyan] Scan DNS / Domain")
    console.print("[cyan][4][/cyan] Exit\n")

    return Prompt.ask("Choice", choices=["1", "2", "3", "4"])

def save_results(data):
    with open("system_footprint.json", "w") as f:
        json.dump(data, f, indent=4)

    console.print(
        Panel(
            "[bold green]✔ Results saved to system_footprint.json[/bold green]",
            border_style="green"
        )
    )

# -------------------------------
# Handlers
# -------------------------------

def handle_local_scan():
    with console.status("[green]Collecting local system fingerprint..."):
        sys_info = get_local_system_info()

    with console.status("[green]Fetching public IP & geolocation..."):
        ip_info = get_ip_info("json")

    console.print(render_table("🖥️ Local System Fingerprint", sys_info))
    console.print(render_table("🌍 Network & Geolocation", ip_info))

    save_results({
        "target": "local",
        "system_info": sys_info,
        "ip_info": ip_info
    })

def handle_remote_ip():
    target_ip = Prompt.ask("Enter target IP")

    with console.status(f"[green]Querying intel for {target_ip}..."):
        ip_info = get_ip_info(target_ip)

    console.print(render_table(f"🌍 Remote IP: {target_ip}", ip_info))

    save_results({
        "target": target_ip,
        "ip_info": ip_info
    })

def handle_dns_target():
    domain = Prompt.ask("Enter domain (e.g. example.com)")

    with console.status("[green]Resolving DNS records..."):
        dns_info = resolve_domain(domain)

    console.print(render_table("📡 DNS Resolution", dns_info))

    ips = dns_info.get("Resolved IPs")
    if not ips:
        return

    target_ip = ips[0]

    with console.status(f"[green]Enriching IP {target_ip}..."):
        ip_info = get_ip_info(target_ip)

    console.print(render_table("🌍 IP Intelligence", ip_info))

    save_results({
        "target": domain,
        "dns_info": dns_info,
        "ip_info": ip_info
    })

# -------------------------------
# Entry Point
# -------------------------------

def main():
    while True:
        banner()
        choice = main_menu()

        if choice == "1":
            handle_local_scan()
        elif choice == "2":
            handle_remote_ip()
        elif choice == "3":
            handle_dns_target()
        elif choice == "4":
            console.print("\n[bold red]Exiting.[/bold red]")
            sys.exit(0)

        Prompt.ask("\nPress Enter to return to menu", default="")

if __name__ == "__main__":
    main()

