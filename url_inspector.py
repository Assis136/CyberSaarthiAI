import re
import ipaddress
from urllib.parse import urlsplit, unquote


SHORTENERS = {
    "bit.ly", "tinyurl.com", "t.co",
    "is.gd", "cutt.ly", "shorturl.at",
    "rb.gy", "ow.ly"
}

SUSPICIOUS_WORDS = {
    "login", "verify", "update", "secure",
    "account", "banking", "kyc", "wallet",
    "password", "payment", "claim", "prize"
}

FINANCIAL_WORDS = {
    "bank", "banking", "kyc", "wallet",
    "upi", "payment", "account"
}

URGENCY_WORDS = {
    "urgent", "immediately", "suspend",
    "blocked", "expire", "verify"
}


def inspect_url(url):
    if not isinstance(url, str) or not url.strip():
        raise ValueError("Please enter a URL.")

    url = url.strip()

    if len(url) > 2048:
        raise ValueError("URL is too long.")

    if any(ord(char) < 32 or char.isspace() for char in url):
        raise ValueError("URL contains invalid whitespace or control characters.")

    if not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*://", url):
        url = "https://" + url

    try:
        parsed = urlsplit(url)
        hostname = parsed.hostname
    except ValueError:
        raise ValueError("Invalid URL format.")

    if parsed.scheme.lower() not in ("http", "https"):
        raise ValueError("Only HTTP and HTTPS URLs can be inspected.")

    if not hostname:
        raise ValueError("Please enter a valid URL with a domain name.")

    hostname = hostname.lower().rstrip(".")

    warnings = []
    score = 0
    decoded_url = unquote(url).lower()

    # Embedded credentials
    if parsed.username is not None or parsed.password is not None:
        score += 30
        warnings.append(
            "URL contains embedded username or password information."
        )

    # IP address domain
    try:
        ipaddress.ip_address(hostname)
        score += 30
        warnings.append(
            "Website uses an IP address instead of a normal domain name."
        )
    except ValueError:
        pass

    # Punycode
    if hostname.startswith("xn--") or ".xn--" in hostname:
        score += 25
        warnings.append(
            "Domain contains internationalised characters encoded as punycode."
        )

    # Shortened URL
    if hostname in SHORTENERS:
        score += 25
        warnings.append(
            "URL uses a shortened link that hides its final destination."
        )

    # HTTP
    if parsed.scheme.lower() == "http":
        score += 15
        warnings.append(
            "URL uses HTTP instead of encrypted HTTPS."
        )

    # Excessive subdomains
    if hostname.count(".") >= 4:
        score += 15
        warnings.append(
            "Domain contains an unusually large number of subdomains."
        )

    # Suspicious keywords
    matched_words = sorted(
        word for word in SUSPICIOUS_WORDS
        if re.search(r"\b" + re.escape(word) + r"\b", decoded_url)
    )

    if matched_words:
        keyword_score = min(25, len(matched_words) * 5)
        score += keyword_score

        warnings.append(
            "URL contains potentially sensitive keywords: "
            + ", ".join(matched_words)
        )

    # Financial and account-related combination
    matched_financial = FINANCIAL_WORDS.intersection(
        set(re.findall(r"[a-z0-9]+", decoded_url))
    )

    if len(matched_financial) >= 2:
        score += 15
        warnings.append(
            "URL combines multiple financial or account-related terms."
        )

    # Suspicious urgency combination
    matched_urgency = URGENCY_WORDS.intersection(
        set(re.findall(r"[a-z0-9]+", decoded_url))
    )

    if matched_urgency:
        score += 10
        warnings.append(
            "URL contains urgency or account-verification language."
        )

    # Long URL
    if len(url) > 150:
        score += 10
        warnings.append(
            "URL is unusually long and may contain complex parameters."
        )

    score = min(score, 100)

    if score >= 60:
        risk = "HIGH"
    elif score >= 25:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    if not warnings:
        warnings.append(
            "No obvious suspicious URL patterns were detected."
        )

    safety_steps = [
        "Never enter passwords, OTPs, UPI PINs or banking details "
        "on an unverified website.",
        "Check the website address carefully before using it.",
        "Verify important links through the organisation's official website "
        "or app.",
        "Do not trust a website only because it displays HTTPS."
    ]

    return {
        "url": url,
        "domain": hostname,
        "risk_level": risk,
        "risk_score": score,
        "warning_signs": warnings,
        "safety_steps": safety_steps,
        "inspection_type": "Offline URL structure analysis",
        "disclaimer": (
            "This is a preliminary structural assessment, not a "
            "reputation lookup or guarantee that the website is safe."
        )
    }