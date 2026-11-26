from datetime import date


def validate_date(value):
    if not isinstance(value, str):
        raise ValueError("Enter a valid date in YYYY-MM-DD format.")
    try:
        parsed = date.fromisoformat(value)
    except ValueError:
        raise ValueError("Enter a valid date in YYYY-MM-DD format.") from None
    if parsed.isoformat() != value:
        raise ValueError("Date must be in YYYY-MM-DD format.")
    return value


def validate_record(customer, service_type, domain, expires_on):
    customer = customer.strip()
    domain = domain.strip().lower()
    if not customer or len(customer) > 100:
        raise ValueError("Customer name must be 1 to 100 characters.")
    if service_type not in ("domain", "hosting"):
        raise ValueError("Service type must be domain or hosting.")
    labels = domain.split(".")
    if len(domain) > 253 or len(labels) < 2:
        raise ValueError("Enter a domain name like example.com.")
    for label in labels:
        if not (
            1 <= len(label) <= 63
            and label.isascii()
            and label.replace("-", "").isalnum()
            and not label.startswith("-")
            and not label.endswith("-")
        ):
            raise ValueError("Domain name is invalid.")
    return customer, service_type, domain, validate_date(expires_on)
