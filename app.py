from flask import Flask, request, jsonify, render_template
import requests
import os

app = Flask(__name__)

def get_google_config():
    api_key = os.environ.get("GOOGLE_API_KEY") or "AIzaSyBSBhj8AQBbGuUPN2kXXJ_iNfddxSjlv9A"
    cx = os.environ.get("GOOGLE_CX") or "07b519493764f4659"
    return api_key, cx

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/search")
def search():
    query = request.args.get("q")
    url = "https://www.googleapis.com/customsearch/v1"
    api_key, cx = get_google_config()

    params = {
        "key": api_key,
        "cx": cx,
        "q": query,
        "num": 10
}

    response = requests.get(url, params=params)
    data = response.json()

    results = [
        {
            "title": item["title"],
            "link": item["link"],
            "snippet": item["snippet"]
        }
        for item in data.get("items", [])
    ]

    return jsonify(results)

if __name__ == "__main__":
    app.run(debug=True)
