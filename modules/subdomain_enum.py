import socket
import os

from concurrent.futures import ThreadPoolExecutor


def resolve_subdomain(full_domain: str):

    try:

        ip = socket.gethostbyname(full_domain)

        return {
            "subdomain": full_domain,
            "ip": ip
        }

    except Exception:

        return None


def enumerate_subdomains(domain: str):

    discovered = []

    base_path = os.path.dirname(os.path.dirname(__file__))

    wordlist_path = os.path.join(base_path, "wordlists", "subdomains.txt")
    
    

    try:

        with open(wordlist_path, "r") as file:

            subdomains = file.read().splitlines()

    except FileNotFoundError:

        return None

    full_domains = [f"{sub}.{domain}" for sub in subdomains]

    with ThreadPoolExecutor(max_workers=20) as executor:

        results = executor.map(resolve_subdomain, full_domains)

    for result in results:

        if result is not None:

            discovered.append(result)

    return discovered