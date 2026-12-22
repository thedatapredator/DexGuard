from email import policy
from email.parser import Parser
from email.utils import parseaddr
import re

def status_symbol(value):
    value = value.lower()

    if "pass" in value:
        return "[+] PASS"
    elif "fail" in value:
        return "[!] FAIL"
    elif "softfail" in value:
        return "[!] SOFTFAIL"
    elif "neutral" in value:
        return "[-] NEUTRAL"
    elif "none" in value:
        return "[-] NONE"

    return "[-] UNKNOWN"

def extract_authentication_results(message):
    """Extract SPF, DKIM, and DMARC results."""

    auth_headers = message.get_all("Authentication-Results", [])

    combined = " ".join(auth_headers)

    results = {
        "spf": "unknown",
        "dkim": "unknown",
        "dmarc": "unknown"
    }

    for protocol in results:

        match = re.search(
            rf"\b{protocol}\s*=\s*([a-zA-Z]+)",
            combined,
            re.IGNORECASE
        )

        if match:
            results[protocol] = match.group(1).lower()

    return results

def extract_received_headers(message):
    """Return the Received routing headers."""

    return message.get_all("Received", [])

def get_domain(address):
    """Extract domain from an email address."""

    _, email_address = parseaddr(address)

    if "@" not in email_address:
        return ""

    return email_address.rsplit("@", 1)[1].lower()

def email_header_analyzer():

    print("\n" + "=" * 65)
    print(" DEXGUARD :: EMAIL HEADER ANALYZER")
    print("=" * 65)

    print("""
Paste the raw email header below.

When finished:
Windows : press ENTER, then CTRL+Z, then ENTER
Linux   : press CTRL+D
macOS   : press CTRL+D

The header is analyzed locally.
""")

    lines = []

    try:
        while True:
            line = input()
            lines.append(line)

    except EOFError:
        pass

    raw_header = "\n".join(lines)

    if not raw_header.strip():
        print("\n[!] No email header supplied.")
        return

    try:
        message = Parser(policy=policy.default).parsestr(raw_header)

    except Exception as error:
        print(f"\n[!] Could not parse header: {error}")
        return

    sender = message.get("From", "Unknown")
    reply_to = message.get("Reply-To", "Not Present")
    return_path = message.get("Return-Path", "Not Present")
    subject = message.get("Subject", "Not Present")
    date = message.get("Date", "Unknown")
    message_id = message.get("Message-ID", "Not Present")

    from_domain = get_domain(sender)
    reply_domain = get_domain(reply_to)
    return_domain = get_domain(return_path)

    auth = extract_authentication_results(message)

    received_headers = extract_received_headers(message)

    warnings = []

    if (
        from_domain
        and reply_domain
        and from_domain != reply_domain
    ):
        warnings.append(
            f"Reply-To domain differs from sender "
            f"({from_domain} -> {reply_domain})"
        )

    if (
        from_domain
        and return_domain
        and from_domain != return_domain
    ):
        warnings.append(
            f"Return-Path domain differs from sender "
            f"({from_domain} -> {return_domain})"
        )

    if auth["spf"] == "fail":
        warnings.append("SPF authentication failed.")

    if auth["dkim"] == "fail":
        warnings.append("DKIM authentication failed.")

    if auth["dmarc"] == "fail":
        warnings.append("DMARC authentication failed.")

    print("\n" + "-" * 65)
    print(" MESSAGE INFORMATION")
    print("-" * 65)

    print(f"From        : {sender}")
    print(f"Reply-To    : {reply_to}")
    print(f"Return-Path : {return_path}")
    print(f"Subject     : {subject}")
    print(f"Date        : {date}")
    print(f"Message-ID  : {message_id}")

    print("\n" + "-" * 65)
    print(" AUTHENTICATION")
    print("-" * 65)

    print(
        f"SPF          : "
        f"{status_symbol(auth['spf'])} ({auth['spf']})"
    )

    print(
        f"DKIM         : "
        f"{status_symbol(auth['dkim'])} ({auth['dkim']})"
    )

    print(
        f"DMARC        : "
        f"{status_symbol(auth['dmarc'])} ({auth['dmarc']})"
    )

    print("\n" + "-" * 65)
    print(" MESSAGE ROUTE")
    print("-" * 65)

    if received_headers:

        print(
            f"\nReceived hops detected: "
            f"{len(received_headers)}"
        )

        for number, header in enumerate(
            reversed(received_headers),
            start=1
        ):

            cleaned = " ".join(header.split())

            print(f"\nHop {hop_number}")
            print(cleaned)

    else:
        print("\n[-] No Received headers detected.")

    print("\n" + "-" * 65)
    print(" ANALYSIS")
    print("-" * 65)

    if warnings:

        for warning in warnings:
            print(f"[!] {warning}")

    else:
        print("[+] No obvious header inconsistencies detected.")

    print("\nImportant:")
    print(
        "Header analysis alone cannot determine whether "
        "an email is legitimate."
    )

    print("\n" + "=" * 65)
