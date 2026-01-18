import requests
from config import Config

def get_technical_data(symbol: str):
    """Fetches comprehensive technical market data for cryptocurrency analysis.

    This tool retrieves price action, volume trends, and market metrics from CoinMarketCap
    and formats them specifically for multi-timeframe technical sentiment analysis.
    """
    url = "https://pro-api.coinmarketcap.com/v1/cryptocurrency/quotes/latest"
    parameters = {'symbol': symbol.upper(), 'convert': 'USD'}
    headers = {
        'Accepts': 'application/json',
        'X-CMC_PRO_API_KEY': Config.CMC_API_KEY,
    }

    try:
        response = requests.get(url, headers=headers, params=parameters, timeout=10)
        data = response.json()

        if 'data' in data and symbol.upper() in data['data']:
            coin_data = data['data'][symbol.upper()]
            quote = coin_data['quote']['USD']

            # Extract comprehensive data
            name = coin_data.get('name', 'Unknown')
            symbol_display = coin_data.get('symbol', symbol.upper())
            rank = coin_data.get('cmc_rank', 'N/A')

            # Price data
            price = quote.get('price', 0)

            # Market data
            market_cap = quote.get('market_cap')
            volume_24h = quote.get('volume_24h')
            volume_change_24h = quote.get('volume_change_24h')
            market_cap_dominance = quote.get('market_cap_dominance')

            # Supply data
            circulating_supply = coin_data.get('circulating_supply')
            max_supply = coin_data.get('max_supply')

            # Price changes (multi-timeframe)
            percent_change_1h = quote.get('percent_change_1h')
            percent_change_24h = quote.get('percent_change_24h')
            percent_change_7d = quote.get('percent_change_7d')
            percent_change_30d = quote.get('percent_change_30d')
            percent_change_60d = quote.get('percent_change_60d')
            percent_change_90d = quote.get('percent_change_90d')

            # Format technical analysis data
            output = f"Technical Market Data for {name} ({symbol_display}) - Rank #{rank}\n\n"

            # Short-term indicators (1h-24h)
            output += f"**SHORT-TERM INDICATORS (1h-24h):**\n"
            output += f"Current Price: ${price:,.2f}\n"
            if percent_change_1h is not None:
                output += f"1h Price Change: {percent_change_1h:+.2f}%\n"
            if percent_change_24h is not None:
                output += f"24h Price Change: {percent_change_24h:+.2f}%\n"
            if volume_24h is not None:
                output += f"24h Volume: ${volume_24h:,.0f}\n"
            if volume_change_24h is not None:
                output += f"24h Volume Change: {volume_change_24h:+.2f}%\n"

            # Medium-term indicators (7d-30d)
            output += f"\n**MEDIUM-TERM INDICATORS (7d-30d):**\n"
            if percent_change_7d is not None:
                output += f"7d Price Change: {percent_change_7d:+.2f}%\n"
            if percent_change_30d is not None:
                output += f"30d Price Change: {percent_change_30d:+.2f}%\n"

            # Long-term indicators (60d-90d)
            output += f"\n**LONG-TERM INDICATORS (60d-90d):**\n"
            if percent_change_60d is not None:
                output += f"60d Price Change: {percent_change_60d:+.2f}%\n"
            if percent_change_90d is not None:
                output += f"90d Price Change: {percent_change_90d:+.2f}%\n"

            # Market structure
            output += f"\n**MARKET STRUCTURE:**\n"
            if market_cap is not None:
                output += f"Market Cap: ${market_cap:,.0f}\n"
            if market_cap_dominance is not None:
                output += f"Market Cap Dominance: {market_cap_dominance:.2f}%\n"
            if circulating_supply is not None and max_supply is not None:
                supply_ratio = (circulating_supply / max_supply) * 100
                output += f"Circulating/Max Supply Ratio: {supply_ratio:.2f}%\n"
            elif circulating_supply is not None and max_supply is None:
                output += f"Supply Status: Unlimited supply (inflationary)\n"

            output += f"\n**ANALYSIS GUIDELINES:**\n"
            output += f"- Analyze momentum divergences between timeframes\n"
            output += f"- Consider volume confirmation (price moves with volume changes)\n"
            output += f"- Identify trend reversals vs continuations\n"
            output += f"- Assess risk based on conflicting timeframe signals\n"

            return output.strip()

        elif 'status' in data and 'error_message' in data['status']:
            return f"Error from CoinMarketCap API: {data['status']['error_message']}"

        return f"Could not find technical data for {symbol}."

    except requests.exceptions.Timeout:
        return f"Request to CoinMarketCap API timed out. Please try again."

    except requests.exceptions.RequestException as e:
        return f"Error connecting to CoinMarketCap API: {str(e)}"

    except Exception as e:
        return f"Unexpected error fetching technical data: {str(e)}"
