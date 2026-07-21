import whois


def clean_field(value):

    if isinstance(value,list):
        return value[0]
    return value

def get_whois_info(domain: str):
    """
    Retrieve WHOIS information for a given domain
    """

    try:
        data = whois.whois(domain)

        return{
            "domain" : data.domain_name,
            "registrar": data.registrar,
            "creation_date": data.creation_date,
            "expiration_date": data.expiration_date,
            "name_servers": data.name_servers
        }
    except Exception:
        return None