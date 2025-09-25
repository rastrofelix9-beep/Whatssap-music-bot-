python
from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

@app.route("/webhook", methods=["POST"])
def whatsapp_reply():
    incoming_msg = request.form.get("Body")
    response = MessagingResponse()
    msg = response.message()

    if "joyeuse" in incoming_msg.lower():
        msg.body("🎶 Voici une musique joyeuse: https://exemple.com/musique_joyeuse.mp3")
    elif "triste" in incoming_msg.lower():
        msg.body("🎵 Voici une musique triste: https://exemple.com/musique_triste.mp3")
    else:
        msg.body("Salut! Dis-moi quel style de musique tu veux 🎧")

    return str(response)

if __name__ == "__main__":
    app.run()
