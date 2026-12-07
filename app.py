from flask import Flask, render_template, request, jsonify
from chatbot import get_response
from database import create_database, save_chat, get_all_chats, get_chat_by_id
from database import insert_sample_data
app = Flask(__name__)

create_database()
insert_sample_data()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()

    user_message = data["message"]
    language = data["language"]

    bot_response = get_response(user_message, language)

    save_chat(user_message, bot_response, language)

    return jsonify({
        "response": bot_response
    })
@app.route("/history", methods=["GET"])
def history():

    chats = get_all_chats()

    history = []

    for chat in chats:
        history.append({
            "id": chat[0],
            "question": chat[1],
            "answer": chat[2],
            "language": chat[3],
            "created_at": chat[4]
        })

    return jsonify(history)
@app.route("/history/<int:chat_id>", methods=["GET"])
def history_by_id(chat_id):

    chat = get_chat_by_id(chat_id)

    if chat is None:
        return jsonify({"error": "Chat not found"}), 404

    return jsonify({
        "id": chat[0],
        "question": chat[1],
        "answer": chat[2],
        "language": chat[3],
        "created_at": chat[4]
    })



if __name__ == "__main__":
    app.run(debug=True)