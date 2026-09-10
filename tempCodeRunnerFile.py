import httpx
import asyncio


async def get_data():
  async with httpx.AsyncClient() as client:
      response= await client.get("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&include_24hr_change=true")
      data=response.json()
      print(data)