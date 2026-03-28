import re
from urllib.parse import urlparse

def normalize_url(url):
    if not url.startswith("http://") and not url.startswith("https://"):
        url = "http://" + url
    return url

def get_domain(url):
    parsed = urlparse(url)
    return parsed.netloc

def is_ip_address(domain):
    ip_pattern = r"^\d{1,3}(\.\d{1,3}){3}$"
    return re.match(ip_pattern, domain) is not None