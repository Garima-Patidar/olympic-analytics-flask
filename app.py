
from flask import Flask, render_template

app = Flask(__name__)

# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Tableau dashboard page
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


# Tableau story page
@app.route("/story")
def story():
    return render_template("story.html")


if __name__ == "__main__":
    app.run(debug=True)
