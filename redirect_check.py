import requests

def check_redirects(url):
    results = []
    try:
        response = requests.get(url, timeout=8, allow_redirects=True)
        hops = len(response.history)

        if hops > 1:
            results.append({
                "score": 15 + (hops * 5),
                "message": f"Redirect chain detected ({hops} hops)"
            })
    except:
        results.append({
            "score": 15,
            "message": "Error following redirects"
        })

    return results
