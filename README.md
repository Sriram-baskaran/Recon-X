# Recon-X

Recon-X is a lightweight command-line reconnaissance tool for gathering basic DNS, WHOIS, subdomain, and HTTP metadata about a single domain.

It is intended for authorized security testing and asset discovery only.

## Features

- Resolve a domain to its IPv4 address
- Retrieve WHOIS registration information (registrar, dates, name servers)
- Brute-force subdomains from a bundled wordlist (concurrent DNS resolution)
- Fingerprint the root web service over HTTP/HTTPS (URL, status code, server header, page title)
- Colored terminal output via Rich
- Simple Typer CLI with `scan` and `version` commands
- Cross-platform: works on Windows, Linux, and macOS

## Quick start on Windows

The bundled `venv/` was created on Linux and **will not work on Windows**. Use one of the following methods:

### Option A: Automated setup (PowerShell)

```powershell
# Run from E:\recon-x
.\setup.ps1
```

### Option B: Automated setup (Command Prompt)

```cmd
:: Run from E:\recon-x
setup.bat
```

### Option C: Manual setup

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py scan example.com
```

### Option D: Install as a package (runnable from anywhere)

```powershell
pip install .
recon-x scan example.com
```

## Quick start on Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py scan example.com
```

Or install as a package:

```bash
pip install .
recon-x scan example.com
```

## Usage

```bash
python main.py scan example.com
python main.py version
python main.py --help
```

### Example output

```
Starting Recon-X scan on: example.com
IP Address: 93.184.216.34

WHOIS Information
Registrar: Example Registrar
Creation Date: ...
Expiration Date: ...
Name Servers: ...

Subdomain Enumeration
www.example.com -> 93.184.216.34
api.example.com -> 93.184.216.34

HTTP Fingerprinting
URL: https://example.com/
Status Code: 200
Server: ExampleServer
Title: Example Domain
```

## Project layout

| Path | Purpose |
|------|---------|
| `main.py` | CLI entry point and scan orchestration |
| `modules/dns_resolver.py` | Root domain DNS resolution |
| `modules/whois_lookup.py` | WHOIS registration lookup |
| `modules/subdomain_enum.py` | Wordlist-based subdomain enumeration |
| `modules/http_fingerprint.py` | HTTP/HTTPS service fingerprinting |
| `utils/validator.py` | Target normalization and validation |
| `wordlists/subdomains.txt` | Subdomain prefix wordlist |
| `requirements.txt` | Python dependencies |
| `pyproject.toml` | Package configuration (installable via `pip install .`) |
| `setup.ps1` / `setup.bat` | Windows setup scripts |
| `.gitignore` | Excludes `venv/`, `__pycache__/`, reports, etc. |

## Current limitations

- IPv4-only DNS resolution (`socket.gethostbyname`)
- Only 10 subdomain prefixes in the bundled wordlist
- No report persistence (terminal output only)
- Scan stages are fail-fast: one failed stage stops the rest
- No configuration file or environment variables

## ⚠️ Legal and ethical use

Only run Recon-X against domains and infrastructure that you own or have explicit written authorization to test. Unauthorized scanning may violate laws and terms of service.

## Planned improvements

See the project roadmap for upcoming work: dependency cleanup, decoupled scan stages, logging, IPv6 support, report generation (JSON/CSV/Markdown), custom wordlists, tests, and CI.
