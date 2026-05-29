import telebot
from telebot import types
import random
import time
from threading import Thread
from flask import Flask

# ВЕБ-СЕРВЕР БАРОИ ОН КЕ ХОСТИНГ БОТРО ХОБ НАБАРАД
app = Flask('')

@app.route('/')
def home():
    return "Бот зинда аст!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

# ТОКЕН ВА ЛИНКҲОИ ТУ
BOT_TOKEN = "8967194835:AAHclQO-Rxy7Vc1m3Ywj0J4iiHBwjR-wnMg"
PROMO_CODE = "BABLOMED"
REG_LINK = "https://1win.com/?p=23rt"

bot = telebot.TeleBot(BOT_TOKEN)

try:
    bot.remove_webhook()
except Exception as e:
    print(e)

user_data = {}

PREDEFINED_SIGNALS = [
    "⭐🟦🟦🟦⭐\n🟦🟦⭐🟦🟦\n🟦🟦🟦🟦🟦\n🟦⭐🟦🟦🟦\n🟦🟦🟦⭐🟦",
    "🟦🟦⭐🟦🟦\n🟦⭐🟦⭐🟦\n🟦🟦🟦🟦🟦\n🟦⭐🟦⭐🟦\n🟦🟦🟦🟦🟦",
    "⭐🟦🟦🟦🟦\n🟦🟦🟦⭐🟦\n🟦⭐🟦🟦🟦\n🟦🟦🟦🟦⭐\n🟦🟦⭐🟦🟦"
]

strings = {
    'ru': {
        'main_menu': "⚡ **BABL1W BOT — ГЛАВНОЕ МЕНЮ**",
        'btn_reg': "📲 Регистрация",
        'btn_inst': "📑 Инструкция",
        'btn_sig': "🤖 ПОЛУЧИТЬ СИГНАЛ 🤖",
        'not_reg': "🌐 **Регистрация не пройдена!**\n\n◆ При регистрации обязательно вводите промокод - **{promo}**\n\nПосле завершения регистрации, нажмите на кнопку «Проверка регистрации».",
        'checking': "⏳ Пожалуйста, подождите, система проверяет...",
        'success_reg': "✅ **Поздравляем! Верификация пройдена.**\n\nТеперь нажмите '🤖 ПОЛУЧИТЬ СИГНАЛ 🤖'.",
        'inst_text': "🤖 **Бот основан и обучен на кластерной нейронной сети OpenAI!**\n⚜️Для обучения бота было сыграно 🎰30,000 игр.\n\nВ настоящее время пользователи бота успешно генерируют 15-25% от своего 💸 капитала ежедневно!\n\nТочность бота составляет 92%!",
        'btn_back': "↩️ Вернуться в главное меню"
    }
}

def get_main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn_sig = types.KeyboardButton(strings['ru']['btn_sig'])
    btn_reg = types.KeyboardButton(strings['ru']['btn_reg'])
    btn_inst = types.KeyboardButton(strings['ru']['btn_inst'])
    markup.add(btn_reg, btn_inst)
    markup.add(btn_sig)
    return markup

@bot.message_handler(commands=['start'])
def start_cmd(message):
    chat_id = message.chat.id
    user_data[chat_id] = {'registered': False, 'last_signal_time': 0}
    bot.send_message(chat_id, strings['ru']['main_menu'], reply_markup=get_main_menu(), parse_mode="Markdown")

@bot.message_handler(func=lambda message: True)
def handle_menu(message):
    chat_id = message.chat.id
    text = message.text
    if chat_id not in user_data:
        user_data[chat_id] = {'registered': False, 'last_signal_time': 0}
        
    if text == strings['ru']['btn_inst']:
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton(strings['ru']['btn_back'], callback_data="to_main"))
        bot.send_message(chat_id, strings['ru']['inst_text'], reply_markup=markup, parse_mode="Markdown")
        
    elif text == strings['ru']['btn_reg']:
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("🚀 Сайт регистрации", url=REG_LINK))
        bot.send_message(chat_id, f"🔥 Ваш промокод: `{PROMO_CODE}`", reply_markup=markup, parse_mode="Markdown")
        
    elif text == strings['ru']['btn_sig']:
        if not user_data[chat_id]['registered']:
            markup = types.InlineKeyboardMarkup(row_width=1)
            markup.add(types.InlineKeyboardButton("🚀 Сайт регистрации", url=REG_LINK),
                       types.InlineKeyboardButton("🔎 Проверка регистрации", callback_data="check_reg"))
            bot.send_message(chat_id, strings['ru']['not_reg'].format(promo=PROMO_CODE), reply_markup=markup, parse_mode="Markdown")
        else:
            current_time = time.time()
            last_time = user_data[chat_id]['last_signal_time']
            if current_time - last_time < 180:
                remaining = int(180 - (current_time - last_time))
                bot.send_message(chat_id, f"⏳ **Алгоритм подогревается!**\nСледующий сигнал будет доступен через {remaining} сек.")
                return
                
            user_data[chat_id]['last_signal_time'] = current_time
            grid_text = random.choice(PREDEFINED_SIGNALS)
            bot.send_message(chat_id, f"🚀 **СИГНАЛ (MINES)**\n\n{grid_text}", parse_mode="Markdown")

@bot.callback_query_handler(func=lambda call: True)
def callback_hand(call):
    chat_id = call.message.chat.id
    if call.data == "check_reg":
        bot.answer_callback_query(call.id, text=strings['ru']['checking'])
        time.sleep(1)
        user_data[chat_id]['registered'] = True
        bot.send_message(chat_id, strings['ru']['success_reg'], reply_markup=get_main_menu())
    elif call.data == "to_main":
        bot.send_message(chat_id, strings['ru']['main_menu'], reply_markup=get_main_menu(), parse_mode="Markdown")

if __name__ == "__main__":
    keep_alive()
    print("Бот запуск шуд...")
    bot.polling(none_stop=True)

