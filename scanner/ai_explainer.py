def explain_ioc(ioc, ioc_type, analysis):
    verdict = analysis.get("verdict", "Unknown")

    if verdict == "Malicious":
        return f"{ioc_type} {ioc} is malicious due to multiple detections."
    elif verdict == "Suspicious":
        return f"{ioc_type} {ioc} is suspicious and needs review."
    elif verdict == "Clean":
        return f"{ioc_type} {ioc} appears clean."
    else:
        return f"No sufficient data to classify {ioc_type} {ioc}."
