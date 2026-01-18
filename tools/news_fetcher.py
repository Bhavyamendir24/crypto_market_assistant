import requests
from config import Config
from datetime import datetime

def get_latest_news(symbol: str, limit: int = 5):
    """Fetches the latest news headlines for a specific cryptocurrency from CoinDesk/CryptoCompare API."""
    symbol = symbol.upper()

    # Using CryptoCompare News API (powers CoinDesk data)
    url = "https://data-api.cryptocompare.com/news/v1/article/list"

    headers = {
        'authorization': f'Apikey {Config.COINDESK_API_KEY}',
        'Accept': 'application/json'
    }

    # Parameters to filter news by cryptocurrency
    params = {
        'categories': symbol,  # Filter by cryptocurrency
        'excludeCategories': 'Sponsored',  # Exclude sponsored content
        'limit': limit  # Number of articles to fetch
    }

    try:
        response = requests.get(url, headers=headers, params=params, timeout=10)

        if response.status_code == 200:
            data = response.json()

            # Check if articles are present in the Data field
            if 'Data' in data and len(data['Data']) > 0:
                articles = data['Data']

                # Format the news articles for the LLM to summarize
                news_text = f"Latest news articles for {symbol} ({len(articles)} articles found):\n\n"

                for idx, article in enumerate(articles, 1):
                    title = article.get('TITLE', 'No title')
                    body = article.get('BODY', 'No description available')
                    published_at = article.get('PUBLISHED_ON', '')
                    source_info = article.get('SOURCE_INFO', {})
                    source_name = source_info.get('NAME', 'Unknown Source') if isinstance(source_info, dict) else 'Unknown Source'
                    url_link = article.get('URL', '') or article.get('GUID', '')
                    categories = article.get('CATEGORIES', '')

                    # Format timestamp if available
                    time_str = ''
                    if published_at:
                        try:
                            # PUBLISHED_ON is usually a Unix timestamp
                            dt = datetime.fromtimestamp(int(published_at))
                            time_str = dt.strftime('%Y-%m-%d %H:%M UTC')
                        except:
                            time_str = str(published_at)

                    news_text += f"Article {idx}:\n"
                    news_text += f"Title: {title}\n"
                    news_text += f"Body: {body[:300]}{'...' if len(body) > 300 else ''}\n"  # Limit body to 300 chars
                    news_text += f"Source: {source_name}\n"
                    if time_str:
                        news_text += f"Published: {time_str}\n"
                    if categories:
                        news_text += f"Categories: {categories}\n"
                    if url_link:
                        news_text += f"URL: {url_link}\n"
                    news_text += "\n"

                return news_text
            else:
                return f"No recent news articles found for {symbol}. The cryptocurrency might be less covered in recent news, or try a different symbol."

        elif response.status_code == 401:
            return f"Authentication failed with CoinDesk API. Please check your API key."

        elif response.status_code == 429:
            return f"Rate limit exceeded for CoinDesk API. Please try again later."

        else:
            return f"Failed to fetch news from CoinDesk API. Status code: {response.status_code}"

    except requests.exceptions.Timeout:
        return f"Request to CoinDesk API timed out. Please try again."

    except requests.exceptions.RequestException as e:
        return f"Error connecting to CoinDesk API: {str(e)}"

    except Exception as e:
        return f"Unexpected error fetching news: {str(e)}"
