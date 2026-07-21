import typer
from rich import print

from utils.validator import normalize_target, is_valid_domain
from core.orchestrator import run_scan

app = typer.Typer()


@app.command()
def scan(target: str):

    target = normalize_target(target)

    if not is_valid_domain(target):
        print("[bold red]Invalid domain provided.[/bold red]")
        return

    run_scan(target)


@app.command()
def version():
    print("[bold blue]Recon-X v1.0[/bold blue]")


if __name__ == "__main__":
    app()