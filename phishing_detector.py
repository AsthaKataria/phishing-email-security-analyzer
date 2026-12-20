import re
import ipaddress
from urllib.parse import urlparse

# Suspicious email keywords
suspicious_keywords = [
    "urgent",
    "verify your account",
    "password",
    "account suspended",
    "click here",
    "immediately",
    "bank account",
    "free prize",
    "confirm your identity",
    "limited time"
]

# Common URL shortening services
shortener_domains = [
    "bit.ly",
    "tinyurl.com",
    "t.co",
    "is.gd",
    "cutt.ly",
    "ow.ly"
]

# Words that may indicate an impersonation attempt
suspicious_domain_terms = [
    "login",
    "verify",
    "secure",
    "account",
    "update"
]


def analyze_email(email):

    score = 0
    findings = []
    urls = []
    domains = []

    email_lower = email.lower()

    # 1. Check suspicious keywords
    for keyword in suspicious_keywords:

        if keyword in email_lower:
            score += 10
            findings.append(
                f"Suspicious keyword detected: {keyword}"
            )

    # 2. Extract URLs
    urls = re.findall(
        r'https?://[^\s<>"\']+',
        email,
        re.IGNORECASE
    )

    if urls:
        score += 15
        findings.append(
            f"Found {len(urls)} URL(s) in the email"
        )

    # 3. Analyse each URL
    for url in urls:

        parsed_url = urlparse(url)
        hostname = parsed_url.hostname

        if not hostname:
            continue

        hostname = hostname.lower()
        domains.append(hostname)

        # 4. Detect IP-based URLs
        try:
            ip = ipaddress.ip_address(hostname)

            if ip.is_private:
                findings.append(
                    f"Private IP address found: {hostname}"
                )
            else:
                findings.append(
                    f"IP-based URL found: {hostname}"
                )

            score += 20

        except ValueError:
            pass

        # 5. Detect URL shorteners
        if hostname in shortener_domains:

            findings.append(
                f"URL shortener detected: {hostname}"
            )

            score += 15

        # 6. Detect suspicious domain terms
        matched_terms = [
            term for term in suspicious_domain_terms
            if term in hostname
        ]

        if matched_terms:

            findings.append(
                f"Potentially suspicious domain terms: "
                f"{', '.join(matched_terms)}"
            )

            score += 10

    # 7. Restrict score to 100
    score = min(score, 100)

    # 8. Classify risk
    if score >= 50:
        risk = "High Risk"

    elif score >= 20:
        risk = "Medium Risk"

    else:
        risk = "Low Risk"

    return {
        "risk_score": score,
        "risk_level": risk,
        "findings": findings,
        "urls": urls,
        "domains": domains
    }