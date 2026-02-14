import requests

KEYWORDS = ["password", "otp", "verify", "login", "confirm"]

def check_content(url):
    results = []
    try:
        r = requests.get(url, timeout=8)
        content = r.text.lower()

        if "<form" in content and "password" in content:
            results.append({
                "score": 35,
                "message": "Login form with password field detected"
            })

        for k in KEYWORDS:
            if k in content:
                results.append({
                    "score": 5,
                    "message": f"Suspicious keyword found in page content: {k}"
                })
    except:
        results.append({
            "score": 10,
            "message": "Unable to fetch page content"
        })

    return results
