from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/services")
def services():
    return "<h2>Hospital Services: OPD, Emergency, Pharmacy, ICU</h2>"

@app.route("/contact")
def contact():
    return "<h2>Contact Us: +91-9876543210</h2>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
