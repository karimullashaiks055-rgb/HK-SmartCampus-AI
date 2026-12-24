
from flask import Flask, render_template, request, jsonify
from database import initialize_database, save_chat, get_all_faqs
from chatbot import get_bot_response

app = Flask(__name__)

# Initialize database
initialize_database()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()

    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({"response": "Please enter a question."})

    bot_response = get_bot_response(user_message)

    save_chat(user_message, bot_response)

    return jsonify({"response": bot_response})


@app.route("/admin")
def admin():
    faqs = get_all_faqs()
    return render_template("admin.html", faqs=faqs)


if __name__ == "__main__":
    app.run(debug=True)
