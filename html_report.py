import json


def generate_html_report():

    with open("security_report.json", "r") as file:
        report = json.load(file)

    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Web Security Assessment Report</title>

        <style>
            body {
                font-family: Arial, sans-serif;
                background-color: #f4f4f4;
                padding: 30px;
            }

            h1 {
                text-align: center;
                color: #222;
            }

            .container {
                background: white;
                padding: 20px;
                margin: 20px auto;
                max-width: 900px;
                border-radius: 10px;
            }

            table {
                width: 100%;
                border-collapse: collapse;
            }

            th, td {
                padding: 12px;
                border: 1px solid #ddd;
                text-align: left;
            }

            th {
                background-color: #333;
                color: white;
            }

            .present {
                color: green;
                font-weight: bold;
            }

            .missing {
                color: red;
                font-weight: bold;
            }
        </style>
    </head>

    <body>

        <h1>Web Security Assessment Report</h1>
    """

    # SSL/TLS CERTIFICATE REPORT

    ssl_data = report.get("SSL/TLS Certificate")

    if ssl_data:

        html += f"""
        <div class="container">

            <h2>SSL/TLS Certificate Analysis</h2>

            <p><strong>Status:</strong> {ssl_data['status']}</p>

            <p><strong>Expiration Date:</strong>
            {ssl_data['expiration_date']}</p>

            <p><strong>Remaining Days:</strong>
            {ssl_data['remaining_days']}</p>

            <p><strong>Issuer:</strong>
            {ssl_data['issuer']}</p>

        </div>
        """

    # SECURITY HEADER REPORT

    for page, data in report.items():

        if page == "SSL/TLS Certificate":
            continue

        html += f"""
        <div class="container">

            <h2>{page}</h2>

            <h3>Security Score: {data['score']}/100</h3>

            <table>

                <tr>
                    <th>Security Header</th>
                    <th>Status</th>
                </tr>
        """

        for header, status in data["headers"].items():

            css_class = "present" if status == "PRESENT" else "missing"

            html += f"""
                <tr>
                    <td>{header}</td>
                    <td class="{css_class}">{status}</td>
                </tr>
            """

        html += """
            </table>

        </div>
        """

    html += """
    </body>
    </html>
    """

    with open("security_report.html", "w", encoding="utf-8") as file:
        file.write(html)

    print("\nHTML report successfully created!")
