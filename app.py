from flask import Flask
from flask import render_template
from flask import request

from pipeline import run_pipeline

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():

    question = request.form["question"]

    result = run_pipeline(question)

    return render_template(
        "index.html",
        result=result,
        question=question
    )


if __name__ == "__main__":
    app.run(debug=True)