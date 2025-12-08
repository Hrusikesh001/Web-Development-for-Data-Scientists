from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def hello_world():
    name = "Jack"
    language = "Python"
    luckyno = [1, 23, 45, 29, 78]
    footer = "<p> Copyright 2025 | All rights reserved.</p>"
    return render_template("index.html", name = name, lang = language, lucky = luckyno, footer = footer)

app.run(debug=True)