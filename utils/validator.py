import re

def normalize_target(target: str) -> str:
    """
    Normalize the target input by removing protocols and trailing slashes.

    """
    target = target.strip()
    target = re.sub(r"^https?://", "",target)

    target = target.rstrip("/")
    return target

def is_valid_domain(domain: str) -> bool:
    """
    Validate domain format
    """

    pattern = r"^(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}$"

    result = re.match(pattern, domain) is not None

    

    return result is not None
    