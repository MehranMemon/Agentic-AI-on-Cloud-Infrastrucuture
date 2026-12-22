from flask import Flask, render_template, request, jsonify
from agent import ask_agent

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():
    try:
        data = request.get_json(silent=True) or {}
        instruction = data.get("instruction", "").strip()

        if not instruction:
            return jsonify({
                "success": False,
                "error": "Please enter an instruction."
            }), 400

        if len(instruction) > 2000:
            return jsonify({
                "success": False,
                "error": "Instruction is too long."
            }), 400

        answer = ask_agent(instruction)

        return jsonify({
            "success": True,
            "response": answer
        })

    except Exception:
        app.logger.exception("Agent request failed")
        return jsonify({
            "success": False,
            "error": "The AI assistant encountered an error."
        }), 500


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )