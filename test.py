import requests

def fetch_lore(term):
    # 1. Back to the Lexicanum base URL
    base_url = "https://wh40k.lexicanum.com/mediawiki/api.php"

    # 2. The exact same parameters from earlier
    parameters = {
        "action": "query",
        "prop": "extracts",
        "titles": term,
        "exintro": "1",
        "explaintext": "1",
        "redirects": "1",
        "format": "json"
    }

    # 3. THE FORGED ID CARD (User-Agent Header)
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    # 4. Make the request, passing BOTH the parameters and the fake header
    response = requests.get(base_url, params=parameters, headers=headers)

    return response.json()

fetch_lore("Space Marines")
