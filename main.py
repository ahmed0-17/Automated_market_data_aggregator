import httpx
import asyncio
import json
import pathlib
import logging


logging_dir=pathlib.Path("log")
logging_dir.mkdir(exist_ok=True)
logging_path= logging_dir / "app.log"
logging.basicConfig(
    level=logging.INFO,
    filename=logging_path,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger=logging.getLogger(__name__)

async def get_data():
  async with httpx.AsyncClient() as client:
  
        results= await  asyncio.gather(
        client.get("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&include_24hr_change=true"),
        client.get("https://api.coingecko.com/api/v3/simple/price?ids=ethereum&vs_currencies=usd&include_24hr_change=true"),
        client.get("https://api.coingecko.com/api/v3/simple/price?ids=solana&vs_currencies=usd&include_24hr_change=true"),
        return_exceptions=True)
        successful_result=[]
        for result in results:
          if isinstance(result, Exception):
           logger.error(f"Request failed: {result}")
           continue
          try:
           result.raise_for_status()
           data = result.json()
           if not data:
             logger.error("API returned empty data")
             continue
       
           logger.info(" Market Data fetched successfully")
           successful_result.append(data)      
        
          except httpx.HTTPStatusError as exc:
           logger.exception(f"HTTP Error {exc.response.status_code} while requesting {exc.request.url}")
           continue
          
  return successful_result

#normalize data
def normalize_data(data):
    aggregator = []

    for item in data:
        if "bitcoin" in item:
            coin = item["bitcoin"]
            aggregator.append({
                "symbol": "BTC",
                "price_usd": coin["usd"],
                "change_24h": coin["usd_24h_change"]
            })

        elif "ethereum" in item:
            coin = item["ethereum"]
            aggregator.append({
                "symbol": "ETH",
                "price_usd": coin["usd"],
                "change_24h": coin["usd_24h_change"]
            })

        elif "solana" in item:
            coin = item["solana"]
            aggregator.append({
                "symbol": "SOL",
                "price_usd": coin["usd"],
                "change_24h": coin["usd_24h_change"]
            })
    logger.info("Data is normalized")
    return aggregator




results=asyncio.run(get_data())

if not results:
    logger.error("No market data was fetched . Stopping application")

else:
 normalized_data=normalize_data(results)
 print(normalized_data)

 data_dir = pathlib.Path("data")
 data_dir.mkdir(exist_ok=True)

 file_path = data_dir / "market_data.json"

 with open(file_path, "w") as file:
    json.dump(normalized_data, file, indent=4)


