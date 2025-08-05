
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from config import BOT_TOKEN
from handlers import start, import_meat, sales, debts, report
from database import create_tables

async def main():
    bot = Bot(token=BOT_TOKEN, parse_mode=ParseMode.HTML)
    dp = Dispatcher()

    create_tables()

    dp.include_routers(
        start.router,
        import_meat.router,
        sales.router,
        debts.router,
        report.router
    )

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
