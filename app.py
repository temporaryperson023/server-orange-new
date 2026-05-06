from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

# DO NOT call app.run() here — Vercel handles the server itself
