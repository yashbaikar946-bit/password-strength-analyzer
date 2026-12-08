
from flask import Flask, render_template, request
from password_checker import analyze_password


app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 4096


# Home page
@app.route("/", methods=["GET"])
def home():

    return render_template("index.html")


# Password analysis
@app.route("/analyze", methods=["POST"])
def analyze():

    password = request.form.get("password", "")

    try:
        result = analyze_password(password)

        return render_template(
            "result.html",
            result=result
        )

    except ValueError as error:

        return render_template(
            "index.html",
            error=str(error)
        ), 400


# Handle large requests
@app.errorhandler(413)
def request_entity_too_large(error):

    return render_template(
        "index.html",
        error="Input is too large. Please enter a shorter password."
    ), 413


# Run Flask application
if __name__ == "__main__":

    app.run(debug=False)
