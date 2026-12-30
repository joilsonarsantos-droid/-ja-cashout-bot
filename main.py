import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    texto = """
🏀 BEM-VINDO AO J.A CASHOUT!

Inteligência e análise de basquete.

Comandos disponíveis:

/jogos - Jogos do dia
/analise - Análise pré-jogo
/times - Consultar equipes
/estatisticas - Estatísticas
/ajuda - Ajuda

Prepare-se para analisar o basquete com inteligência!
"""
    bot.reply_to(message, texto)

@bot.message_handler(commands=['ajuda'])
def ajuda(message):
    bot.reply_to(message, "🏀 J.A CASHOUT — Assistente de análises de basquete.")

bot.infinity_polling()
