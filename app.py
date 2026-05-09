from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

def review_code(code):
    score = 100
    issues = []

    if "print(" in code:
        issues.append("Use logging instead of print for professional code.")
        score -= 10

    if "eval(" in code:
        issues.append("Security risk: eval() should not be used.")
        score -= 30

    if len(code.splitlines()) < 3:
        issues.append("Code is too short for proper review.")
        score -= 10

    if not issues:
        issues.append("Code looks good.")

    return {
        "score": max(score, 0),
        "issues": issues,
        "suggestion": "Improve readability, add comments, and handle errors properly."
    }

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/review", methods=["POST"])
def review():
    data = request.json
    code = data.get("code", "")

    if not code:
        return jsonify({"error": "Code is required"}), 400

    result = review_code(code)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)