
import os
import hmac
import telebot
from flask import Flask, request, abort

TOKEN = os.environ["BOT_TOKEN"]
SECRET = os.environ["WEBHOOK_SECRET"]
URL = os.environ["RENDER_EXTERNAL_URL"]

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(
        message,
        "🏀 BEM-VINDO AO J.A CASHOUT!\n\n"
        "Inteligência e análise de basquete.\n\n"
        "/jogos - Jogos do dia\n"
        "/analise - Análise pré-jogo\n"
        "/times - Consultar equipes\n"
        "/estatisticas - Estatísticas\n"
        "/ajuda - Ajuda"
    )

@bot.message_handler(commands=["jogos"])
def jogos(message):
    bot.reply_to(message, "🏀 Consulta de jogos: módulo em construção.")

@bot.message_handler(commands=["analise"])
def analise(message):
    bot.reply_to(message, "📊 Análises pré-jogo: módulo em construção.")

@bot.message_handler(commands=["times"])
def times(message):
    bot.reply_to(message, "🏀 Consulta de equipes: módulo em construção.")

@bot.message_handler(commands=["estatisticas"])
def estatisticas(message):
    bot.reply_to(message, "📈 Estatísticas: módulo em construção.")

@bot.message_handler(commands=["ajuda"])
def ajuda(message):
    bot.reply_to(message, "🏀 J.A CASHOUT — Use /start para ver os comandos.")

@app.route("/", methods=["GET"])
def home():
    return "J.A CASHOUT ONLINE!", 200

@app.route("/webhook/" + SECRET, methods=["POST"])
def webhook():
    if not hmac.compare_digest(
        request.headers.get("X-Telegram-Bot-Api-Secret-Token", ""),
        SECRET
    ):
        abort(403)

    update = telebot.types.Update.de_json(
        request.get_data().decode("utf-8")
    )
    bot.process_new_updates([update])
    return "OK", 200

bot.remove_webhook()
bot.set_webhook(
    url=f"{URL}/webhook/{SECRET}",
    secret_token=SECRET
)
