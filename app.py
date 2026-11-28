import os
from flask import Flask, render_template, request, flash
from dotenv import load_dotenv
from utils.code_analyzer import analyze_python
from utils.ai_reviewer import review_code

load_dotenv()
app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "change-this-development-key")

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    code = ""
    if request.method == "POST":
        code = request.form.get("code", "")
        if not code.strip():
            flash("Paste some Python code first.", "error")
        elif len(code) > 12000:
            flash("Please keep the submitted code under 12,000 characters.", "error")
        else:
            local_checks = analyze_python(code)
            ai_result = review_code(code)
            result = {"local": local_checks, "ai": ai_result}
    return render_template("index.html", result=result, code=code)

if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG", "false").lower() == "true")
