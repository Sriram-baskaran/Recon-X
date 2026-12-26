import requests
from bs4 import BeautifulSoup

def fingerprint_web_server(target: str):
    urls=[
        f"http://{target}",
        f"https://{target}"    
    ]

    for url in urls:
        try:
            response = requests.get(
                url,
                timeout=5,
                allow_redirects= True
            )

            server= response.headers.get("Server","Unknown")
            soup= BeautifulSoup(response.text,"html.parser")
            title = soup.title.string.strip() if soup.title else "No Title"

            return {
                "url": response.url,
                "status_code": response.status_code,
                "server": server,
                "title": title
            }
        except Exception:
            continue
    return None
        
