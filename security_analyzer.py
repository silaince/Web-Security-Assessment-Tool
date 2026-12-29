import urllib.request
import json
import ssl
import socket
import certifi
from datetime import datetime

def analyze_security_headers(url):
    print("\n===== SECURITY HEADER ANALYSIS =====")

    try:
        request = urllib.request.Request(url, method="GET")

        with urllib.request.urlopen(request, timeout=5) as response:
            headers = response.headers

            security_headers = {
                "Content-Security-Policy": "Content Security Policy",
                "Strict-Transport-Security": "HTTPS Strict Transport Security",
                "X-Content-Type-Options": "MIME Type Protection",
                "X-Frame-Options": "Clickjacking Protection",
                "Referrer-Policy": "Referrer Policy"
            }

            results = {}

            for header, description in security_headers.items():
                if header in headers:
                    results[header] = "PRESENT"
                    print(f"{description}: PRESENT")
                else:
                    results[header] = "MISSING"
                    print(f"{description}: MISSING")

            return results

    except Exception as error:
        print("Analysis error:", error)
        return None
def calculate_security_score(results):
    total_headers = len(results)
    present_headers = sum(
        1 for status in results.values()
        if status == "PRESENT"
    )

    score = (present_headers / total_headers) * 100

    print(f"\nSecurity Score: {score:.0f}/100")

    return score
def generate_recommendations(results):
    print("\n===== SECURITY RECOMMENDATIONS =====")

    recommendations = {
        "Content-Security-Policy": (
            "Define a Content Security Policy to reduce XSS risks."
        ),
        "Strict-Transport-Security": (
            "Enable HSTS on your HTTPS server to enforce secure connections."
        ),
        "X-Content-Type-Options": (
            "Set this header to nosniff to prevent MIME type sniffing."
        ),
        "X-Frame-Options": (
            "Set this header to DENY or SAMEORIGIN to reduce clickjacking risks."
        ),
        "Referrer-Policy": (
            "Configure a Referrer Policy to control referrer information."
        )
    }

    for header, status in results.items():
        if status == "MISSING":
            print(f"\n[WARNING] {header}")
            print("Recommendation:", recommendations[header])
def calculate_score(results):
    total_headers = len(results)
    present_headers = sum(
        1 for status in results.values()
        if status == "PRESENT"
    )

    return round((present_headers / total_headers) * 100)            
def generate_json_report(insecure_results, secure_results, ssl_results):

    report = {
    "Insecure Page": {
        "headers": insecure_results,
        "score": calculate_score(insecure_results)
    },
    "Secure Page": {
        "headers": secure_results,
        "score": calculate_score(secure_results)
    },
    "SSL/TLS Certificate": ssl_results
}

    with open("security_report.json", "w") as file:
        json.dump(report, file, indent=4)

    print("\nJSON report successfully created!")            

def analyze_ssl_certificate(hostname, port=443):

    print("\n===== SSL/TLS CERTIFICATE ANALYSIS =====")

    try:
        context = ssl.create_default_context(cafile=certifi.where())

        with socket.create_connection(
            (hostname, port), timeout=5
        ) as sock:

            with context.wrap_socket(
                sock, server_hostname=hostname
            ) as secure_socket:

                certificate = secure_socket.getpeercert()

                expiry_timestamp = ssl.cert_time_to_seconds(
                    certificate["notAfter"]
                )

                expiry_date = datetime.fromtimestamp(
                    expiry_timestamp
                )

                remaining_days = (
                    expiry_date.date() - datetime.now().date()
                ).days

                issuer = certificate.get("issuer", ())

                issuer_name = "Unknown"

                for attribute_group in issuer:
                    for key, value in attribute_group:
                         if key == "commonName":
                            issuer_name = value

                print("Certificate: VALID")
                print("Issuer:", issuer_name)
                print("Expiration Date:", expiry_date)
                print("Remaining Days:", remaining_days)

                return {
                    "status": "VALID",
                    "expiration_date": str(expiry_date.date()),
                    "remaining_days": remaining_days,
                    "issuer": issuer_name
                }

    except (OSError, ssl.SSLError, KeyError) as error:

        print("Certificate analysis error:", error)

        return None
