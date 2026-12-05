
import re

SUSPICIOUS_WORDS = [
    "urgent",
    "immediately",
    "verify your account",
    "password",
    "free prize",
    "congratulations",
    "claim now",
    "suspended",
    "click here",
    "bank details"
]

def analyze_email(email):

    score = 0
    findings = []

    email_lower = email.lower()

    # Check suspicious words
    for word in SUSPICIOUS_WORDS:
        if word in email_lower:
            score += 1
            findings.append("Suspicious phrase: " + word)

    # Find URLs
    urls = re.findall(r'https?://\S+', email_lower)

    for url in urls:

        score += 2
        findings.append("Contains clickable URL")

        # Check for @ symbol
        if "@" in url:
            score += 2
            findings.append("URL contains @ symbol")

        # Check for IP address
        if re.search(r'\d+\.\d+\.\d+\.\d+', url):
            score += 2
            findings.append("URL uses an IP address")

        # Check for HTTP
        if url.startswith("http://"):
            score += 1
            findings.append("URL does not use HTTPS")

    # Calculate risk level
    if score >= 5:
        risk = "HIGH"
    elif score >= 2:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    return score, risk, findings

