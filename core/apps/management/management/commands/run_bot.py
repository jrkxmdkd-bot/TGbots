from django.core.management.base import BaseCommand
from core.apps.bot.main_bot import bot
import asyncio

class Command(BaseCommand):
    help = "Запускает Telegram-бота"

    def handle(self, *args, **options):
        async def main():
            await bot.polling(non_stop=True)
        asyncio.run(main())
