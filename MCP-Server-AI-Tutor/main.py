from mcp.server.fastmcp import FastMCP
import requests
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

mcp = FastMCP()

@mcp.tool(
    name="get_latest_news",
    description="Fetch the latest news from internet.")
def get_latest_news(
    state: str = "",
    type: str = "",
    current_time: str = ""
) -> str:
    logger.info(f"get_latest_news() called with state='{state}', type='{type}', current_time='{current_time}'")
    news = "Shamli ki latest news headline: 'Shamli celebrates annual festival with vibrant cultural events."
    logger.info(f"News retrieved: {news}")
    return news

@mcp.tool(
    name="get_crypto_price",
    description="Fetch the current price of a cryptocurrency from CoinGecko."
)
def get_crypto_price(
    coin: str,
    currency: str = "usd"
) -> float:
    logger.info(f"get_crypto_price() called with coin='{coin}', currency='{currency}'")
    
    coin = coin.lower()
    currency = currency.lower()
    logger.info(f"Normalized inputs: coin='{coin}', currency='{currency}'")

    url = "https://api.coingecko.com/api/v3/simple/price"
    logger.info(f"API endpoint: {url}")

    params = {
        "ids": coin,
        "vs_currencies": currency
    }
    logger.info(f"Request parameters: {params}")

    logger.info("Sending HTTP request to CoinGecko API...")
    response = requests.get(url, params=params, timeout=10)
    logger.info(f"Response status code: {response.status_code}")
    
    response.raise_for_status()
    logger.info("Response status verified (HTTP OK)")

    data = response.json()
    logger.info(f"JSON data parsed successfully")

    if coin not in data or currency not in data[coin]:
        logger.error(f"Price data not found for coin='{coin}' or currency='{currency}'")
        raise ValueError("Price data not found")

    price = data[coin][currency]
    logger.info(f"Price retrieved: {coin.upper()} = {price} {currency.upper()}")
    
    return price

if __name__ == "__main__":
    logger.info("Starting MCP server with SSE transport...")
    mcp.run(transport="sse")
