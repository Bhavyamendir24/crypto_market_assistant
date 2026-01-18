import requests
from config import Config

def get_crypto_price(symbol: str):
    """Fetches comprehensive market data for a cryptocurrency from CoinMarketCap."""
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
            fully_diluted_market_cap = quote.get('fully_diluted_market_cap')

            # Supply data
            circulating_supply = coin_data.get('circulating_supply')
            total_supply = coin_data.get('total_supply')
            max_supply = coin_data.get('max_supply')

            # Price changes
            percent_change_1h = quote.get('percent_change_1h')
            percent_change_24h = quote.get('percent_change_24h')
            percent_change_7d = quote.get('percent_change_7d')
            percent_change_30d = quote.get('percent_change_30d')
            percent_change_60d = quote.get('percent_change_60d')
            percent_change_90d = quote.get('percent_change_90d')

            # Format the comprehensive output
            output = f"**{name} ({symbol_display})** - Rank #{rank}\n\n"

            # Price section
            output += f"**Price Information:**\n"
            output += f"Current Price: ${price:,.2f}\n"
            if percent_change_1h is not None:
                output += f"1h Change: {percent_change_1h:+.2f}%\n"
            if percent_change_24h is not None:
                output += f"24h Change: {percent_change_24h:+.2f}%\n"
            if percent_change_7d is not None:
                output += f"7d Change: {percent_change_7d:+.2f}%\n"
            if percent_change_30d is not None:
                output += f"30d Change: {percent_change_30d:+.2f}%\n"
            if percent_change_60d is not None:
                output += f"60d Change: {percent_change_60d:+.2f}%\n"
            if percent_change_90d is not None:
                output += f"90d Change: {percent_change_90d:+.2f}%\n"

            # Market data section
            output += f"\n**Market Data:**\n"
            if market_cap is not None:
                output += f"Market Cap: ${market_cap:,.0f}\n"
            if market_cap_dominance is not None:
                output += f"Market Cap Dominance: {market_cap_dominance:.2f}%\n"
            if fully_diluted_market_cap is not None:
                output += f"Fully Diluted Market Cap: ${fully_diluted_market_cap:,.0f}\n"
            if volume_24h is not None:
                output += f"24h Volume: ${volume_24h:,.0f}\n"
            if volume_change_24h is not None:
                output += f"24h Volume Change: {volume_change_24h:+.2f}%\n"

            # Supply section
            output += f"\n**Supply Information:**\n"
            if circulating_supply is not None:
                output += f"Circulating Supply: {circulating_supply:,.0f} {symbol_display}\n"
            if total_supply is not None:
                output += f"Total Supply: {total_supply:,.0f} {symbol_display}\n"
            if max_supply is not None:
                output += f"Max Supply: {max_supply:,.0f} {symbol_display}\n"
            elif max_supply is None and circulating_supply is not None:
                output += f"Max Supply: Unlimited\n"

            return output.strip()

        elif 'status' in data and 'error_message' in data['status']:
            return f"Error from CoinMarketCap API: {data['status']['error_message']}"

        return f"Could not find data for {symbol}."

    except requests.exceptions.Timeout:
        return f"Request to CoinMarketCap API timed out. Please try again."

    except requests.exceptions.RequestException as e:
        return f"Error connecting to CoinMarketCap API: {str(e)}"

    except Exception as e:
        return f"Unexpected error fetching crypto data: {str(e)}"
