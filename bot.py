import time
import telebot

# Замени 'YOUR_TOKEN' на токен, который получишь у @BotFather
BOT_TOKEN = '8036491266:AAF0_HKhQRnSpJM6GVe393Kj2-PI-LAfOZ0'
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я бот-напоминалка для реабилитации. Напиши /remind, чтобы установить напоминание.")

@bot.message_handler(commands=['remind'])
def set_reminder(message):
    bot.reply_to(message, "Напиши сообщение и через сколько минут напомнить, например: 'Сделать упражнение на растяжку 30'")

@bot.message_handler(func=lambda message: True)
def handle_reminder(message):
    try:
        text, delay_str = message.text.rsplit(' ', 1)
        delay = int(delay_str)
        bot.reply_to(message, f"Хорошо, напомню '{text}' через {delay} минут.")
        
        # Ждём указанное количество минут
        time.sleep(delay * 60)
        
        bot.send_message(message.chat.id, f"⏰ Напоминание: {text}")
    except:
        bot.reply_to(message, "Не понял. Напиши так: 'Текст сообщения 5' (5 = минуты)")

bot.polling()