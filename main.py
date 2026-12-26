import logging
import typer
from rich import print

from utils.validator import normalize_target, is_valid_domain
from modules.dns_resolver import resolve_domain
from modules.whois_lookup import get_whois_info
from modules.subdomain_enum import enumerate_subdomains
from modules.http_fingerprint import fingerprint_web_server

app = typer.Typer()

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)


def run_stage(stage_name: str, func, target: str):
    """
    Run one scan stage safely.
    Returns (True, result) on success, or (False, None) on failure.
    """
    try:
        result = func(target)
        if result is None:
            logging.warning(f"{stage_name} returned no data")
            return False, None
        logging.info(f"{stage_name} completed")
        return True, result
    except Exception as exc:
        logging.error(f"{stage_name} failed: {exc}")
        return False, None


@app.command()
def scan(target: str):
    # Clean and validate the target input
    target = normalize_target(target)

    if not is_valid_domain(target):
        print("[bold red]Invalid domain provided.[/bold red]")
        return

    print(f"[bold green]Starting Recon-X scan on:[/bold green] {target}")

    # Store results so we can print a summary at the end
    results = {}

    # --- Stage 1: DNS ---
    ok, dns = run_stage("DNS", resolve_domain, target)
    results["dns"] = (ok, dns)
    status = "[bold green]OK[/bold green]" if ok else "[bold red]NOT OK[/bold red]"
    print(f"  DNS: {status}")
    if ok:
        print(f"[bold cyan]IP Address:[/bold cyan] {dns['ip']}")

    # --- Stage 2: WHOIS ---
    ok, whois = run_stage("WHOIS", get_whois_info, target)
    results["whois"] = (ok, whois)
    status = "[bold green]OK[/bold green]" if ok else "[bold red]NOT OK[/bold red]"
    print(f"  WHOIS: {status}")
    if ok:
        print("\n[bold yellow]WHOIS Information[/bold yellow]")
        print(f"[bold cyan]Registrar:[/bold cyan] {whois['registrar'] or 'N/A'}")
        print(f"[bold cyan]Creation Date:[/bold cyan] {whois['creation_date'] or 'N/A'}")
        print(f"[bold cyan]Expiration Date:[/bold cyan] {whois['expiration_date'] or 'N/A'}")
        print(f"[bold cyan]Name Servers:[/bold cyan] {whois['name_servers'] or 'N/A'}")

    # --- Stage 3: Subdomains ---
    ok, subs = run_stage("Subdomains", enumerate_subdomains, target)
    results["subdomains"] = (ok, subs)
    status = "[bold green]OK[/bold green]" if ok else "[bold red]NOT OK[/bold red]"
    print(f"  Subdomains: {status}")
    if ok:
        print("\n[bold yellow]Subdomain Enumeration[/bold yellow]")
        if len(subs) == 0:
            print("[bold yellow]OK: No subdomains discovered.[/bold yellow]")
        else:
            for sub in subs:
                print(f"[bold green]{sub['subdomain']}[/bold green] -> {sub['ip']}")

    # --- Stage 4: HTTP Fingerprint ---
    ok, http = run_stage("HTTP", fingerprint_web_server, target)
    results["http"] = (ok, http)
    status = "[bold green]OK[/bold green]" if ok else "[bold red]NOT OK[/bold red]"
    print(f"  HTTP: {status}")
    if ok:
        print("\n[bold yellow]HTTP Fingerprinting[/bold yellow]")
        print(f"[bold cyan]URL:[/bold cyan] {http['url']}")
        print(f"[bold cyan]Status Code:[/bold cyan] {http['status_code']}")
        print(f"[bold cyan]Server:[/bold cyan] {http['server']}")
        print(f"[bold cyan]Title:[/bold cyan] {http['title']}")

    # --- Summary ---
    print("\n[bold yellow]Scan Summary[/bold yellow]")
    for stage_name, (ok, _) in results.items():
        status = "[bold green]OK[/bold green]" if ok else "[bold red]NOT OK[/bold red]"
        print(f"  {stage_name.capitalize()}: {status}")


@app.command()
def version():
    print("[bold blue]Recon-X v1.0[/bold blue]")


if __name__ == "__main__":
    app()