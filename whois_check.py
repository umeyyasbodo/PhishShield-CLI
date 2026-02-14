import whois
from urllib.parse import urlparse
from datetime import datetime

def check_domain_age(url):
    results = []
    domain = urlparse(url).netloc

    try:
        w = whois.whois(domain)
        created = w.creation_date

        if isinstance(created, list):
            created = created[0]

        age_days = (datetime.now() - created).days

        if age_days < 30:
            results.append({
                "score": 40,
                "message": f"Domain created {age_days} days ago (very new)"
            })
    except:
        results.append({
            "score": 20,
            "message": "Unable to determine domain age"
        })

    return results
