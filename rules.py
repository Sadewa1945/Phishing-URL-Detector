from urllib.parse import urlparse
from utils import get_domain, is_ip_address

SUSPICIOUS_KEYWORDS = [
    "login",
    "verify",
    "secure",
    "update",
    "account",
    "banking",
    "signin",
    "confirm"
]

def analyze_url(url):
    score = 0
    reasons = []

    parsed = urlparse(url)
    domain = get_domain(url)

    if parsed.scheme != "https":
        score += 20
        reasons.append("URL tidak menggunakan HTTPS")

    if len(domain) > 25:
        score += 15
        reasons.append("Domain terlalu panjang")

    if "@" in url:
        score += 20
        reasons.append("URL mengandung simbol @")

    if domain.count(".") > 2:
        score += 15
        reasons.append("Terlalu banyak subdomain")

    if "-" in domain:
        score += 10
        reasons.append("Domain mengandung simbol - ")

    for keyword in SUSPICIOUS_KEYWORDS:
        if keyword in url.lower():
            score += 10
            reasons.append(f"Mengandung kata mencurigakan: {keyword}")
            break
    
    if is_ip_address(domain):
        score += 25
        reasons.append("Menggunakan IP address dibagian domain")

    if score >= 60:
        status = "Dangerous"
    elif score >=30:
        status = "Suspicious"
    else:
        status = "Safe"

    return score, status, reasons