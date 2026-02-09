from flask import Flask, render_template, request
import requests

app = Flask(__name__)

BOT_TOKEN = "8521888694:AAHXpH2-zpO-pUPStK7rKmSVtHt4NfxHfMI"
CHAT_ID = "8567905199"

def send_to_telegram(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {
        "chat_id": CHAT_ID,
        "text": text
    }
    response = requests.post(url, data=data)
    print(response.text)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name")
        phone = request.form.get("phone")
        delivery = request.form.get("delivery")
        no_call = request.form.get("no_call")

        message = (
            "🛒 Нова заявка!\n\n"
            f"👤 ПІБ: {name}\n"
            f"📞 Телефон: {phone}\n"
            f"🚚 Доставка: {delivery}\n"
            f"📵 Не дзвонити: {'Так' if no_call else 'Ні'}"
        )

        send_to_telegram(message)
        return "Дякуємо! Ваша заявка відправлена 🚀"

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
