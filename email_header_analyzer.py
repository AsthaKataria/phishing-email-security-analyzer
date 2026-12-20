from email import policy
from email.parser import Parser
import re
import textwrap


def analyze_email_header(header_text):

    clean_header = textwrap.dedent(header_text).lstrip()

    message = Parser(policy=policy.default).parsestr(
        clean_header
    )

    results = {
        "from": message.get("From", "Not found"),
        "reply_to": message.get("Reply-To", "Not found"),
        "return_path": message.get("Return-Path", "Not found"),
        "authentication_results": message.get(
            "Authentication-Results", "Not found"
        ),
        "dkim_signature": message.get(
            "DKIM-Signature", "Not found"
        ),
        "spf": "Not found",
        "dkim": "Not found",
        "dmarc": "Not found"
    }

    auth = results["authentication_results"]

    if auth != "Not found":
        for method in ["spf", "dkim", "dmarc"]:
            match = re.search(
                rf"\b{method}\s*=\s*(pass|fail|softfail|neutral|none|temperror|permerror)\b",
                auth,
                re.IGNORECASE
            )

            if match:
                results[method] = match.group(1).lower()

    return results


if __name__ == "__main__":

    sample_header = """
From: support@example.com
Reply-To: unknown@example.net
Return-Path: bounce@example.com
Authentication-Results: mx.example.com;
    spf=pass;
    dkim=pass;
    dmarc=pass
DKIM-Signature: v=1; a=rsa-sha256; d=example.com; s=mail
"""

    result = analyze_email_header(sample_header)

    for key, value in result.items():
        print(f"{key.upper()}: {value}")