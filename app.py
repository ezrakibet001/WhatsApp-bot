from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

@app.route("/whatsapp", methods=['POST'])
def whatsapp_reply():
    """Respond to incoming WhatsApp messages with simple replies."""
    incoming_msg = request.values.get('Body', '').lower()
    resp = MessagingResponse()
    msg = resp.message()

    if "hello" in incoming_msg:
        msg.body("👋 Hi there! I’m your WhatsApp bot. How can I help?")
    elif "bye" in incoming_msg:
        msg.body("👋 Goodbye! Talk soon.")
    elif "help" in incoming_msg:
        msg.body("You can say *hello*, *bye*, or *help*.")
    else:
        msg.body("Sorry, I didn’t understand that. Try saying *hello* 🙂")

    return str(resp)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
