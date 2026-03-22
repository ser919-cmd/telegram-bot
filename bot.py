import asyncio
from aiogram import Bot, Dispatcher, types

TOKEN = "ՔՈ_TOKENԸ"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message()
async def echo(message: types.Message):
    if message.text == "/start":
        await message.answer("Բոտը աշխատում է 🚀")
    else:
        await message.answer("Գրիր /start")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())