import telebot
from telebot import types
import random

# 🔑 ВСТАВЬ сюда свой токен от @BotFather
TOKEN = "7835792642:AAFvRZ3TRhEu6rGNrhDZCOVuKuNPOKvWEqk"

bot = telebot.TeleBot(TOKEN)

# -------------------
# 🧠 Вопросы "Правда"
# -------------------
truth_list = [
    "Каким цветом у тебя нижнее белье?",
    "Кто тебе нравится?",
    "Что ты чувствуешь при просмотре хентая?",
    "Какая твоя самая чувствительная эрогенная зона? ?",
    "Когда ты последний раз мастурбировал?",
    "Ты когда-нибудь занимался(лась) виртом? хотела бы попробывать?",
    "Что ты всегда хотел(а) попробовать в сексе, но боялся(ась)?",
    "Ты веришь в секс по дружбе?",
    "Какую позу в сексе ты бы хотел(а) попробывать?",
    "Кого бы ты хотел(а) увидеть прямо сейчас?",
    "Ты когда-нибудь флиртовал(а) просто ради забавы?",
    "Смог(ла) бы меня соблазнить?",
    "Что самое милое тебе говорили?",
    "Ты умеешь прощать?",
    "Что тебя больше всего раздражает?",
    "Ты часто смотришь порно?",
    "Какое твоё любимое воспоминание?",
    "Кто тебя чаще всего возбуждает?",
    "Какой жанр порно тебя заводит?",
    "Что бы ты сказал(а) себе из прошлого?",
]

# --------------------
# 💥 Задания "Действие"
# --------------------
dare_list = [
    "Скинь фото своего нижнего белья я хочу посмотреть как оно сидит на тебе!",
    "Расскажи про свой первый секс 😂",
    "Сделай мне комплимент .",
    "Притворись котиком 30 секунд 😺",
    "Отправь голосовое с фразой: «хочу тебя!»",
    "скинь эротический стикер который хочешь повторить со мной.",
    "Отправь 3 случайных пошлых стикера без объяснений.",
    "Скажи: «Завтра будет лучший день!»",
    "Сделай фото, где ты улыбаешься, и отправь в чат 😊",
    "Изобрази кошку 10 секунд 🎬",
    "Назови три вещи, без которых не можешь жить.",
    "Отправь песню, которая тебя описывает.",
    "Скажи смешное слово трижды подряд 😂",
    "Расскажи факт о себе, который мало кто знает.",
    "Скажи три вещи, за которые ты благодарен(на).",
    "Отправь случайную фотографию с телефона.",
    "Скажи вслух первую мысль, которая пришла в голову.",
    "Придумай прозвище для меня.",
    "Придумай слоган про себя.",
    "Сделай голосовое, где поёшь 3 секунды.",

]

# 🧮 Счётчик "правд" для каждого пользователя
user_truth_count = {}

# --------------------
# 🚀 Команда /start
# --------------------
@bot.message_handler(commands=['start'])
def start_game(message):
    markup = types.InlineKeyboardMarkup()
    truth_btn = types.InlineKeyboardButton("Правда 😇", callback_data="truth")
    dare_btn = types.InlineKeyboardButton("Действие 😈", callback_data="dare")
    markup.add(truth_btn, dare_btn)
    user_truth_count[message.from_user.id] = 0
    bot.send_message(
        message.chat.id,
        "🎲 Добро пожаловать в игру *Правда или Действие!*\n\n"
        "📜 Правила:\n"
        "— Можно выбрать 'Правду' только 2 раза подряд.\n"
        "— После этого нужно выполнить 'Действие'.",
        parse_mode="Markdown",
        reply_markup=markup
    )

# --------------------
# 🕹 Обработка кнопок
# --------------------
@bot.callback_query_handler(func=lambda call: True)
def callback_inline(call):
    user_id = call.from_user.id
    chat_id = call.message.chat.id

    # Если пользователь новый — добавляем в счётчик
    if user_id not in user_truth_count:
        user_truth_count[user_id] = 0

    # Пользователь выбрал "Правду"
    if call.data == "truth":
        if user_truth_count[user_id] >= 2:
            bot.answer_callback_query(call.id, "🚫 Пора выбрать 'Действие'!")
        else:
            question = random.choice(truth_list)
            bot.send_message(chat_id, f"🧠 *Правда:* {question}", parse_mode="Markdown")
            user_truth_count[user_id] += 1

    # Пользователь выбрал "Действие"
    elif call.data == "dare":
        action = random.choice(dare_list)
        bot.send_message(chat_id, f"🔥 *Действие:* {action}", parse_mode="Markdown")
        user_truth_count[user_id] = 0  # сброс счётчика

    # Кнопки под каждым сообщением (чтобы можно было играть дальше)
    markup = types.InlineKeyboardMarkup()
    truth_btn = types.InlineKeyboardButton("Правда 😇", callback_data="truth")
    dare_btn = types.InlineKeyboardButton("Действие 😈", callback_data="dare")
    markup.add(truth_btn, dare_btn)
    bot.send_message(chat_id, "Выбирай дальше 👇", reply_markup=markup)

# --------------------
# 🔁 Запуск бота
# --------------------
print("✅ Бот запущен и готов к игре...")
bot.polling(non_stop=True)
