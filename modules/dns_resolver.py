import socket


def resolve_domain(domain: str):
    """
    Resolve domain to IP address.
    """

    try:

        ip_address = socket.gethostbyname(domain)

        return {
            "domain": domain,
            "ip": ip_address
        }

    except Exception:

        return None