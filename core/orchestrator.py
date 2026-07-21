from rich import print

from modules.dns_resolver import resolve_domain
from modules.whois_lookup import get_whois_info
from modules.subdomain_enum import enumerate_subdomains
from modules.http_fingerprint import fingerprint_web_server


def run_scan(target: str):

    print(f"[bold green]Starting Recon-X scan on:[/bold green] {target}")

    # DNS Resolution
    dns_result = resolve_domain(target)

    if dns_result is None:
        print("[bold red]DNS resolution failed.[/bold red]")
        return

    print(f"[bold cyan]IP Address:[/bold cyan] {dns_result['ip']}")

    # WHOIS
    whois_data = get_whois_info(target)

    if whois_data is None:
        print("[bold red]WHOIS lookup failed.[/bold red]")
        return

    print("\n[bold yellow]WHOIS Information[/bold yellow]")

    print(f"[bold cyan]Registrar:[/bold cyan] {whois_data['registrar'] or 'N/A'}")
    print(f"[bold cyan]Creation Date:[/bold cyan] {whois_data['creation_date'] or 'N/A'}")
    print(f"[bold cyan]Expiration Date:[/bold cyan] {whois_data['expiration_date'] or 'N/A'}")
    print(f"[bold cyan]Name Servers:[/bold cyan] {whois_data['name_servers'] or 'N/A'}")

    # Subdomain Enumeration
    print("\n[bold yellow]Subdomain Enumeration[/bold yellow]")

    subdomains = enumerate_subdomains(target)

    if subdomains is None:
        print("[bold red]Subdomain wordlist not found.[/bold red]")
        return

    if len(subdomains) == 0:
        print("[bold red]No subdomains discovered.[/bold red]")
        return

    for sub in subdomains:
        print(f"[bold green]{sub['subdomain']}[/bold green] -> {sub['ip']}")

    # HTTP Fingerprinting
    print("\n[bold yellow]HTTP Fingerprinting[/bold yellow]")

    http_data = fingerprint_web_server(target)

    if http_data is None:
        print("[bold red]No web service detected.[/bold red]")
        return

    print(f"[bold cyan]URL:[/bold cyan] {http_data['url']}")
    print(f"[bold cyan]Status Code:[/bold cyan] {http_data['status_code']}")
    print(f"[bold cyan]Server:[/bold cyan] {http_data['server']}")
    print(f"[bold cyan]Title:[/bold cyan] {http_data['title']}")