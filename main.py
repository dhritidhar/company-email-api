from flask import Flask, request, jsonify
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept-Language": "en-US,en;q=0.9"
}

def get_email_from_zauba(company):
    search_url = "https://www.zaubacorp.com/companysearchresults/" + company.replace(" ", "%20")
    search_page = requests.get(search_url, headers=headers)

    soup = BeautifulSoup(search_page.text, "html.parser")
    link = soup.find("a", href=True)

    if not link:
        return None

    company_url = "https://www.zaubacorp.com" + link["href"]
    company_page = requests.get(company_url, headers=headers)
    soup2 = BeautifulSoup(company_page.text, "html.parser")

    text = soup2.get_text()
    import re
    match = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.(com|COM)", text)

    return match.group(0) if match else None


@app.route("/email", methods=["GET"])
def get_email():
    company = request.args.get("company")
    if not company:
        return jsonify({"error": "No company name"}), 400

    email = get_email_from_zauba(company)

    return jsonify({"company": company, "email": email})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
