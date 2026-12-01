import os
import asyncio
from aiohttp import web

async def handle(request):
    return web.Response(text="OK")

async def main():
    port = int(os.environ.get('PORT', 3000))
    print(f"Я ЗАПУСТИЛСЯ! Слушаю порт {port}", flush=True)
    
    app = web.Application()
    app.router.add_post('/webhook', handle)
    
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, '0.0.0.0', port)
    await site.start()
    
    # Бесконечный цикл, чтобы сервер не закрывался
    while True:
        await asyncio.sleep(3600)

if __name__ == "__main__":
    asyncio.run(main())
