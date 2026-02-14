import os
import asyncio
import uvicorn
from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.core.config import settings
from app.infrastructure.discord.client import bot
from app.interfaces.http.routes import webhooks

@asynccontextmanager
async def lifespan(app: FastAPI):
    asyncio.create_task(bot.start(settings.DISCORD_TOKEN))
    yield
    if not bot.is_closed():
        await bot.close()

app = FastAPI(title="Dev Studio Bot", lifespan=lifespan)

app.include_router(webhooks.router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)
