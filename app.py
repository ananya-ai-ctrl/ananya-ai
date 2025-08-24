from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello! I am Ananya, Your New AI Companion."

@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get("message")
    # Very simple response system (you can expand later)
    if "hello" in user_input.lower():
        response = "Hi there! I'm Ananya, your AI companion. How are you today?"
    else:
        response = "I'm still learning, but I'm here to chat with you!"
    return jsonify({"reply": response})

if __name__ == "__main__":
    app.run(debug=True)
