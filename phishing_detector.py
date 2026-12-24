import re
from urllib.parse import urlparse


def analyze_email(sender, subject, body):
    """
    Basic phishing screening using email indicators.
    This is a preliminary check, not a definitive verdict.
    """

    score = 0
    reasons = []

    text = f"{subject} {body}".lower()

    # Check suspicious language
    suspicious_words = [
        "urgent",
        "verify your account",
        "password expired",
        "account suspended",
        "claim your prize",
        "click here",
        "unusual activity"
    ]

    for word in suspicious_words:
        if word in text:
            score += 1
            reasons.append(f"Suspicious wording: {word}")

    # Check email sender format
    if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", sender):
        score += 2
        reasons.append("Invalid sender email format")

    # Check links in email body
    urls = re.findall(r"https?://[^\s<>\"']+", body)

    for url in urls:
        domain = urlparse(url).hostname or ""

        if domain.startswith("xn--"):
            score += 2
            reasons.append("Internationalized domain requires review")

        if re.search(r"\d+\.\d+\.\d+\.\d+", domain):
            score += 2
            reasons.append("Link uses an IP address")

    # Classify the result
    if score >= 4:
        risk = "High"
    elif score >= 2:
        risk = "Medium"
    else:
        risk = "Low"

    return {
        "sender": sender,
        "subject": subject,
        "risk_level": risk,
        "score": score,
        "reasons": reasons,
        "recommendation": (
            "Review the email carefully. Do not open suspicious links."
            if risk != "Low"
            else "No obvious phishing indicators detected. "
                 "This does not guarantee the email is safe."
        )
    }


if __name__ == "__main__":

    print("\n===== CYBER GUARDIAN AI =====")
    print("       PHISHING DETECTOR")
    print("============================\n")

    sender = input("Enter sender email: ")
    subject = input("Enter email subject: ")
    body = input("Enter email body: ")

    result = analyze_email(sender, subject, body)

    print("\n===== ANALYSIS RESULT =====")
    for key, value in result.items():
        print(f"{key}: {value}")

    print("===========================\n")