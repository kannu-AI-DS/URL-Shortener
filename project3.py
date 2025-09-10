from flask import Flask, request, redirect
import hashlib

app = Flask(__name__)
urls = {}

@app.route("/shorten", methods=["POST"])
def shorten():
    url = request.form["url"]
    short = hashlib.md5(url.encode()).hexdigest()[:6]
    urls[short] = url
    return f"Short URL: /{short}"

@app.route("/<short>")
def redirect_url(short):
    return redirect(urls.get(short, "/"))

app.run()
