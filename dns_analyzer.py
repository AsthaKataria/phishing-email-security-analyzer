import dns.resolver


def get_txt_records(domain):
    try:
        answers = dns.resolver.resolve(domain, "TXT")
        return [
            b"".join(record.strings).decode("utf-8", errors="replace")
            for record in answers
        ]
    except dns.resolver.NXDOMAIN:
        return ["Domain does not exist."]
    except dns.resolver.NoAnswer:
        return ["No TXT records found."]
    except dns.exception.DNSException as error:
        return [f"DNS lookup error: {error}"]


def analyze_domain(domain):
    spf_records = [
        record for record in get_txt_records(domain)
        if record.startswith("v=spf1")
    ]

    dmarc_records = [
        record for record in get_txt_records(f"_dmarc.{domain}")
        if record.startswith("v=DMARC1")
    ]

    mx_records = []

    try:
        answers = dns.resolver.resolve(domain, "MX")
        for record in answers:
            mx_records.append({
                "preference": record.preference,
                "server": str(record.exchange).rstrip(".")
            })
        mx_records.sort(key=lambda item: item["preference"])

    except dns.exception.DNSException as error:
        mx_records.append({"error": str(error)})

    return {
        "domain": domain,
        "spf": spf_records,
        "dmarc": dmarc_records,
        "mx": mx_records
    }


if __name__ == "__main__":
    result = analyze_domain("google.com")

    for key, value in result.items():
        print(f"\n{key.upper()}:")
        print(value)