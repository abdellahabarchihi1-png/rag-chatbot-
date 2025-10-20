# app.py
from flask import Flask, render_template, request, jsonify
from chatbot import chatbot

app = Flask(
    __name__,
    static_url_path='',
    static_folder='static',
    template_folder='templates'
)

# Historique global simple (en mémoire)
chat_history = ""

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    global chat_history
    data = request.get_json()
    question = data.get("question", "").strip()

    if not question:
        return jsonify({"answer": "⚠️ Veuillez poser une question."})

    # Obtenir la réponse du chatbot
    answer, chat_history = chatbot(question, chat_history)

    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
