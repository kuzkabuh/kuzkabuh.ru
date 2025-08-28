import json

def localbusiness_ld_json(company: dict) -> str:
    data = {
        "@context": "https://schema.org",
        "@type": "AccountingService",
        "name": "KUZ’KA.BUH — бухгалтерия для селлеров маркетплейсов",
        "url": f"https://{company['domain']}/",
        "email": company["email"],
        "telephone": company["phone"],
        "address": {
            "@type": "PostalAddress",
            "addressCountry": "RU",
            "streetAddress": company.get("address", ""),
        },
        "areaServed": "RU",
        "sameAs": [
            f"https://t.me/{company['telegram'].lstrip('@')}",
        ],
    }
    return json.dumps(data, ensure_ascii=False)
