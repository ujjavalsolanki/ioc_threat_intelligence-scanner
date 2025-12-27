import re

def detect_ioc_type(ioc: str) -> str:
    if not ioc:
        return "unknown"

    if re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}", ioc):
        return "ip"

    if re.fullmatch(r"[a-fA-F0-9]{32}", ioc):
        return "md5"

    if re.fullmatch(r"[a-fA-F0-9]{40}", ioc):
        return "sha1"

    if re.fullmatch(r"[a-fA-F0-9]{64}", ioc):
        return "sha256"

    if re.fullmatch(r"[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", ioc):
        return "domain"

    return "unknown"
