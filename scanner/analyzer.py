def analyze_vt_result(vt_data: dict) -> dict:
    if not vt_data:
        return {"verdict": "Unknown"}

    if "error" in vt_data:
        return {"verdict": "Unknown", "reason": vt_data["error"]}

    if "data" not in vt_data:
        return {"verdict": "Unknown"}

    stats = vt_data["data"]["attributes"].get("last_analysis_stats", {})
    malicious = stats.get("malicious", 0)
    suspicious = stats.get("suspicious", 0)

    if malicious > 5:
        verdict = "Malicious"
    elif suspicious > 0:
        verdict = "Suspicious"
    else:
        verdict = "Clean"

    return {
        "verdict": verdict,
        "malicious_count": malicious,
        "suspicious_count": suspicious
    }
