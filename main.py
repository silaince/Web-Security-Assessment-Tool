from security_analyzer import (
    analyze_security_headers,
    calculate_security_score,
    generate_recommendations,
    generate_json_report,
    analyze_ssl_certificate
)
from html_report import generate_html_report
print("===== WEB SECURITY ASSESSMENT TOOL =====")

# Test URLs
insecure_url = "http://127.0.0.1:8000/insecure"
secure_url = "http://127.0.0.1:8000/secure"




print("\n--- INSECURE PAGE ---")
insecure_results = analyze_security_headers(insecure_url)

print("\n--- SECURE PAGE ---")
secure_results = analyze_security_headers(secure_url)




print("\n===== SECURITY SCORE =====")

if insecure_results:
    print("\nInsecure Page Score:")
    calculate_security_score(insecure_results)

if secure_results:
    print("\nSecure Page Score:")
    calculate_security_score(secure_results)


print("\n--- INSECURE PAGE RECOMMENDATIONS ---")

if insecure_results:
    generate_recommendations(insecure_results)

print("\n--- SECURE PAGE RECOMMENDATIONS ---")

if secure_results:
    generate_recommendations(secure_results)

print("\n===== SSL/TLS CERTIFICATE TEST =====")

ssl_results = analyze_ssl_certificate("example.com")


print("\n===== JSON REPORT =====")

if insecure_results and secure_results:
    generate_json_report(insecure_results, secure_results, ssl_results)

print("\n===== HTML REPORT =====")

generate_html_report()    

