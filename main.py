import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton
import random

BOT_TOKEN = 'YOUR_BOT_TOKEN'
bot = telebot.TeleBot(BOT_TOKEN)

# Клавиатура со всеми командами
def main_keyboard():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    buttons = [
        KeyboardButton('/plastic_bottle'),
        KeyboardButton('/glass_jar'),
        KeyboardButton('/battery'),
        KeyboardButton('/plastic_bag'),
        KeyboardButton('/can'),
        KeyboardButton('/newspaper'),
        KeyboardButton('/banana_peel'),
        KeyboardButton('/craft_idea'),
        KeyboardButton('/help')
    ]
    markup.add(*buttons)
    return markup

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "🌍 Привет! Я эко-бот.\n"
        "Нажми на кнопку или напиши команду:\n\n"
        "/plastic_bottle – что делать с пластиковой бутылкой\n"
        "/glass_jar – что делать со стеклянной банкой\n"
        "/battery – как утилизировать батарейку\n"
        "/plastic_bag – про пластиковый пакет\n"
        "/can – про алюминиевую банку\n"
        "/newspaper – про газету\n"
        "/banana_peel – про банановую кожуру\n"
        "/craft_idea – идея поделки из пластика\n"
        "/help – список команд",
        reply_markup=main_keyboard()
    )

@bot.message_handler(commands=['help'])
def help_cmd(message):
    bot.send_message(
        message.chat.id,
        "📋 Команды:\n"
        "/plastic_bottle – пластиковая бутылка\n"
        "/glass_jar – стеклянная банка\n"
        "/battery – батарейка\n"
        "/plastic_bag – пластиковый пакет\n"
        "/can – алюминиевая банка\n"
        "/newspaper – газета\n"
        "/banana_peel – банановая кожура\n"
        "/craft_idea – поделка из пластика"
    )

@bot.message_handler(commands=['plastic_bottle'])
def plastic_bottle(message):
    bot.send_message(
        message.chat.id,
        "🥤 **Пластиковая бутылка**\n"
        "♻️ Переработка: сдать в контейнер для пластика.\n"
        "⏳ Разлагается: 450 лет.\n"
        "💡 Идея: сделай из неё кашпо или кормушку для птиц.",
        parse_mode='Markdown'
    )

@bot.message_handler(commands=['glass_jar'])
def glass_jar(message):
    bot.send_message(
        message.chat.id,
        "🍾 **Стеклянная банка**\n"
        "♻️ Переработка: сдать в контейнер для стекла.\n"
        "⏳ Разлагается: более 1 миллиона лет (практически никогда).\n"
        "💡 Идея: используй как вазу или хранилище для сыпучих продуктов.",
        parse_mode='Markdown'
    )

@bot.message_handler(commands=['battery'])
def battery(message):
    bot.send_message(
        message.chat.id,
        "🔋 **Батарейка**\n"
        "⚠️ НЕЛЬЗЯ выбрасывать в обычный мусор!\n"
        "♻️ Сдавай в специальные пункты приёма (например, в магазинах электроники).\n"
        "⏳ Разлагается: около 100 лет, отравляя почву.",
        parse_mode='Markdown'
    )

@bot.message_handler(commands=['plastic_bag'])
def plastic_bag(message):
    bot.send_message(
        message.chat.id,
        "🛍️ **Пластиковый пакет**\n"
        "♻️ Переработка: некоторые супермаркеты принимают пакеты.\n"
        "⏳ Разлагается: 20 лет.\n"
        "💡 Идея: используй многоразовую сумку вместо пакетов.",
        parse_mode='Markdown'
    )

@bot.message_handler(commands=['can'])
def can(message):
    bot.send_message(
        message.chat.id,
        "🥫 **Алюминиевая банка**\n"
        "♻️ Переработка: сдать в бак для металла.\n"
        "⏳ Разлагается: 200 лет.\n"
        "💡 Идея: из банки можно сделать подставку для телефона.",
        parse_mode='Markdown'
    )

@bot.message_handler(commands=['newspaper'])
def newspaper(message):
    bot.send_message(
        message.chat.id,
        "📰 **Газета**\n"
        "♻️ Переработка: сдать в макулатуру.\n"
        "⏳ Разлагается: 2–4 недели.\n"
        "💡 Идея: использовать для упаковки подарков или растопки.",
        parse_mode='Markdown'
    )

@bot.message_handler(commands=['banana_peel'])
def banana_peel(message):
    bot.send_message(
        message.chat.id,
        "🍌 **Банановая кожура**\n"
        "♻️ Переработка: в компост или как удобрение для растений.\n"
        "⏳ Разлагается: 2–5 недель.\n"
        "💡 Идея: настой из кожуры – отличное удобрение.",
        parse_mode='Markdown'
    )

@bot.message_handler(commands=['craft_idea'])
def craft_idea(message):
    r = random.randint(1, 4)
    if r == 1:
        idea = "🌱 **Кашпо из бутылки:** отрежьте верхушку, сделайте дырочки – готово!"
    elif r == 2:
        idea = "🦋 **Бабочки из пластиковых ложек:** раскрасьте и приклейте усики."
    elif r == 3:
        idea = "🐧 **Кормушка из 5-литровой бутылки:** вырежьте окно, насыпьте корм."
    else:
        idea = "🖌️ **Органайзер из бутылки:** обрежьте пополам, обработайте края."
    bot.send_message(message.chat.id, f"♻️ Идея поделки из пластика:\n{idea}", parse_mode='Markdown')

# Если пользователь пишет что-то незнакомое
@bot.message_handler(func=lambda message: True)
def unknown(message):
    bot.send_message(message.chat.id, "❓ Не понимаю. Нажми /help для списка команд или используй кнопки.")


bot.infinity_polling()
