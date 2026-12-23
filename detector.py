from urllib.parse import urlsplit
import ipaddress


def analyze_url(url):

    score = 0
    warnings = []

    # Check empty URL
    if not url or not url.strip():
        return {
            "score": 0,
            "warnings": ["URL cannot be empty"],
            "result": "Invalid URL"
        }

    url = url.strip()

    # Add HTTPS if scheme is missing
    if "://" not in url:
        url = "https://" + url

    # Parse URL
    try:
        if any(char.isspace() for char in url):
            raise ValueError("URL must not contain spaces.")

        parsed = urlsplit(url)
        hostname = parsed.hostname

        # Allow only HTTP and HTTPS
        if parsed.scheme not in ["http", "https"]:
            raise ValueError("Unsupported URL scheme")

        if not hostname:
            raise ValueError("Hostname is missing")

        # Validate port
        _ = parsed.port

    except ValueError:
        return {
            "score": 0,
            "warnings": [
                "Invalid URL or unsupported URL format"
            ],
            "result": "Invalid URL"
        }

    # 1. Check URL length
    if len(url) > 75:
        score += 1
        warnings.append("Unusually long URL")

    # 2. Check IP address
    is_ip = False

    try:
        ipaddress.ip_address(hostname)
        is_ip = True
        score += 2
        warnings.append("Uses an IP address as hostname")

    except ValueError:
        pass

    # 3. Check username or password
    if parsed.username is not None or parsed.password is not None:
        score += 2
        warnings.append(
            "Contains username or password information"
        )

    # 4. Check hostname hyphen
    if "-" in hostname:
        score += 1
        warnings.append("Hostname contains hyphen")

    # 5. Check subdomains
    if not is_ip and len(hostname.split(".")) > 3:
        score += 1
        warnings.append("Too many hostname sections")

    # 6. Check HTTP
    if parsed.scheme == "http":
        score += 1
        warnings.append("Uses HTTP instead of HTTPS")

    # 7. Check suspicious keywords
    keywords = [
        "verify", "login", "secure",
        "update", "account", "bank"
    ]

    for word in keywords:
        if word in url.lower():
            score += 1
            warnings.append("Contains keyword: " + word)

    # Final classification
    if score >= 3:
        result = "Suspicious URL"
    else:
        result = "No obvious warning signs"

    return {
        "score": score,
        "warnings": warnings,
        "result": result
    }


# Main program
if __name__ == "__main__":

    test_urls = [
        "https://www.wikipedia.org",
        "http://192.168.1.1/login",
        "https://secure-login-example.com/verify-account",
        "javascript:alert(1)",
        "https://"
    ]

    for test_url in test_urls:

        output = analyze_url(test_url)

        print("\nURL:", test_url)
        print("Risk Score:", output["score"])
        print("Warnings:", output["warnings"])
        print("Classification:", output["result"])
        print("-" * 50)