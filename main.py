import json
from datetime import datetime

from scanner.ioc_type_detector import detect_ioc_type
from scanner.vt_client import scan_ip, scan_domain, scan_hash
from scanner.analyzer import analyze_vt_result
from scanner.ai_explainer import explain_ioc

def main():
    ioc = input("Enter IOC (IP / Domain / Hash): ").strip()
    ioc_type = detect_ioc_type(ioc)

    if ioc_type == "unknown":
        print("Invalid IOC.")
        return

    if ioc_type == "ip":
        vt_response = scan_ip(ioc)
    elif ioc_type == "domain":
        vt_response = scan_domain(ioc)
    else:
        vt_response = scan_hash(ioc)

    analysis = analyze_vt_result(vt_response)
    explanation = explain_ioc(ioc, ioc_type, analysis)

    print("\nResult:", analysis)
    print("Explanation:", explanation)

    report = {
        "ioc": ioc,
        "ioc_type": ioc_type,
        "analysis": analysis,
        "explanation": explanation,
        "timestamp": datetime.utcnow().isoformat()
    }

    with open("reports/scan_report.json", "w") as f:
        json.dump(report, f, indent=4)

    print("\nReport saved.")

if __name__ == "__main__":
    main()
