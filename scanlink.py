#!/usr/bin/env python3

import sys
from utils import normalize_url
from whois_check import check_domain_age
from redirect_check import check_redirects
from content_check import check_content
from scoring import calculate_score, verdict

def main():
    if len(sys.argv) != 2:
        print("Usage: scanlink <url>")
        sys.exit(1)

    url = normalize_url(sys.argv[1])
    print(f"\n[+] Target: {url}")

    findings = []

    findings += check_domain_age(url)
    findings += check_redirects(url)
    findings += check_content(url)

    score = calculate_score(findings)
    level = verdict(score)

    print(f"\n[+] Risk Level: {level}")
    print(f"[+] Risk Score: {score}\n")

    print("Reasons:")
    for f in findings:
        print(f"- {f['message']}")

    print("\nAdvice:")
    if level == "DANGEROUS":
        print("❌ Do NOT click or enter credentials.")
    elif level == "SUSPICIOUS":
        print("⚠️ Be cautious. Verify manually.")
    else:
        print("✅ Looks safe, but stay alert.")

if __name__ == "__main__":
    main()
