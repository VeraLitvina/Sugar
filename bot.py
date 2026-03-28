# bot.py
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
import random

print("🔍 Загрузка модулей...")

# ⚠️ ВСТАВЬТЕ СЮДА ВАШ ТОКЕН ОТ @BotFather (в кавычках!)
TOKEN = "8762667519:AAGJwJzD4IC2JxKVTMLubs1dmqvLeyje6Ig"

print(f"🔑 Токен: {TOKEN[:10]}...")

bot = Bot(token=TOKEN)
dp = Dispatcher()

print("✅ Бот инициализирован")

# ============================================
# ОТВЕТЫ БОТА
# ============================================
RESPONSES = {
    'музык': 'Зависит от настроения... Иногда начинаю с бита, иногда с мелодии.',
    'привет': '...Привет. (немного улыбается) Я как раз работал над новым битом.',
    'genius': 'GENIUS LAB... Это мое убежище.',
    'успех': 'Успех — это делать то, что любишь.',
    'бтс': 'BTS... Мои братья.',
}

DEFAULT_RESPONSES = [
    '...Интересно. А что ты сам думаешь?',
    'Понимаю. Продолжай.',
    'Просто делай то, что любишь.'
]

def get_response(message):
    lower_message = message.lower()
    for key, value in RESPONSES.items():
        if key in lower_message:
            return value
    return random.choice(DEFAULT_RESPONSES)

# ============================================
# КНОПКИ
# ============================================
def get_keyboard():
    kb = [
        [KeyboardButton(text="🎵 О музыке")],
        [KeyboardButton(text="🎧 GENIUS LAB")],
        [KeyboardButton(text="✨ Успех")],
    ]
    return ReplyKeyboardMarkup(keyboard=kb, resize_keyboard=True)

# ============================================
# ОБРАБОТЧИКИ
# ============================================
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    print(f"📩 Команда /start от {message.from_user.first_name}")
    await message.answer(
        f"🎤 Привет, {message.from_user.first_name}!\n\n"
        f"...Привет. (улыбается)\n"
        f"Я как раз работал над новым битом.",
        reply_markup=get_keyboard()
    )

@dp.message()
async def handle_message(message: types.Message):
    text = message.text
    print(f"📩 Сообщение: {text}")
    
    if text == "🎵 О музыке":
        text = "Как ты пишешь музыку?"
    elif text == "🎧 GENIUS LAB":
        text = "Расскажи о GENIUS LAB"
    elif text == "✨ Успех":
        text = "Что такое успех?"
    
    await asyncio.sleep(1)
    response = get_response(text)
    await message.answer(response)

# ============================================
# ЗАПУСК
# ============================================
async def main():
    print("🚀 Запуск polling...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    print("▶️  Запуск скрипта...")
    asyncio.run(main())