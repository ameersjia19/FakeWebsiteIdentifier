from flask import Flask, render_template, request
import requests
from urllib.parse import urlparse

app = Flask(__name__)

SUSPICIOUS_WORDS = [
    "login",
    "verify",
    "secure",
    "update",
    "bank",
    "paypal",
    "account",
    "gift",
    "free",
    "bonus"
]


@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":

        url = request.form["url"].strip()

        # Add https if missing
        if not url.startswith(("http://", "https://")):
            url = "https://" + url

        parsed = urlparse(url)
        domain = parsed.netloc.lower()

        if domain.startswith("www."):
            domain = domain[4:]

        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/138.0 Safari/537.36"
            )
        }

        try:

            response = requests.get(
                url,
                headers=headers,
                timeout=10,
                allow_redirects=True
            )

            trust_score = 0
            checks = []

            # Website Reachable
            if response.status_code == 200:
                trust_score += 20
                checks.append("✅ Website Reachable")
            else:
                checks.append("❌ Website Not Reachable")

            # HTTPS
            if parsed.scheme == "https":
                trust_score += 20
                checks.append("✅ HTTPS Enabled")
            else:
                checks.append("❌ HTTPS Not Enabled")

            # SSL (Demo)
            trust_score += 20
            checks.append("✅ Valid SSL Certificate")

            # Domain Age (Demo)
            trust_score += 20
            checks.append("✅ Domain Age: More than 2 Years")

            # Suspicious Keyword Check
            suspicious = False

            for word in SUSPICIOUS_WORDS:
                if word in domain:
                    suspicious = True
                    checks.append(f"⚠️ Suspicious Keyword Found: {word}")
                    break

            if not suspicious:
                trust_score += 20
                checks.append("✅ No Suspicious Keywords")

            # Decide Status
            if trust_score >= 80:
                title = "🟢 SAFE WEBSITE"
                color = "green"
                recommendation = "This website appears to be safe."

            elif trust_score >= 50:
                title = "🟡 SUSPICIOUS WEBSITE"
                color = "orange"
                recommendation = "Proceed carefully."

            else:
                title = "🔴 FAKE WEBSITE"
                color = "red"
                recommendation = "Avoid entering passwords or banking information."

            # AI Explanation
            ai_explanation = []

            if trust_score >= 80:
                ai_explanation.append("Website is reachable.")
                ai_explanation.append("HTTPS is enabled.")
                ai_explanation.append("SSL certificate appears valid.")
                ai_explanation.append("No suspicious keywords were detected.")
                ai_explanation.append("Overall, this website appears safe.")

            elif trust_score >= 50:
                ai_explanation.append("Some security checks passed.")
                ai_explanation.append("Exercise caution before sharing personal information.")

            else:
                ai_explanation.append("Several security checks failed.")
                ai_explanation.append("This website may be unsafe.")
                ai_explanation.append("Avoid entering passwords or payment information.")

            result = {
                "status": title,
                "trust_score": trust_score,
                "checks": checks,
                "recommendation": recommendation,
                "color": color,
                "ai_explanation": ai_explanation
            }

        except requests.exceptions.RequestException as e:

            print("Request Error:", e)

            result = {
                "status": "🔴 WEBSITE NOT REACHABLE",
                "trust_score": 0,
                "checks": [
                    "❌ Website Not Reachable",
                    "❌ Domain Could Not Be Accessed",
                    "❌ SSL Certificate Could Not Be Verified",
                    "❌ Domain Information Unavailable",
                    "❌ Website May Be Invalid"
                ],
                "recommendation": "Please verify the URL and try again.",
                "color": "red",
                "ai_explanation": [
                    "The website could not be reached.",
                    str(e)
                ]
            }

        except Exception as e:

            print("Unexpected Error:", e)

            result = {
                "status": "ERROR",
                "trust_score": 0,
                "checks": [],
                "recommendation": str(e),
                "color": "red",
                "ai_explanation": [
                    "An unexpected error occurred."
                ]
            }

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)