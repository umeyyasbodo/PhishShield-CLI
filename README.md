# PhishShield CLI

Personal Python CLI tool to detect phishing/scam URLs.

## Features
- CLI-based scanner
- URL checks: domain age, content keywords, redirects
- Outputs: SAFE / SUSPICIOUS / DANGEROUS + reasons + advice

## Tech Stack
- Python 3
- Libraries: requests, python-whois, tldextract
- CLI tool with modular design
- Tested on WSL Ubuntu / Kali

## Usage
1. Clone repo
2. Create virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
