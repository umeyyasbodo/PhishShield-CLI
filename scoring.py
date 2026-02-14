def calculate_score(findings):
    return sum(f["score"] for f in findings)

def verdict(score):
    if score >= 70:
        return "DANGEROUS"
    elif score >= 35:
        return "SUSPICIOUS"
    return "SAFE"
