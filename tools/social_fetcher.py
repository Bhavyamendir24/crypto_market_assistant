import requests
from config import Config
from datetime import datetime

def get_social_sentiment(symbol: str):
    """Fetches overall crypto market sentiment using Alternative.me Fear & Greed Index (FREE).

    Note: This API provides overall market sentiment, not coin-specific social data.
    The Fear & Greed Index applies to the entire crypto market.
    """
    symbol = symbol.upper()

    # Alternative.me Crypto Fear & Greed Index - FREE, no API key needed
    fng_url = "https://api.alternative.me/fng/"

    try:
        # Get Fear & Greed Index data (last 7 days for trend analysis)
        response = requests.get(fng_url, params={'limit': 7}, timeout=10)

        if response.status_code == 200:
            data = response.json()

            # Check if data is present
            if 'data' in data and len(data['data']) > 0:
                # Get current and historical data
                current = data['data'][0]
                historical = data['data'][1:] if len(data['data']) > 1 else []

                # Extract current sentiment
                current_value = int(current.get('value', 0))
                current_classification = current.get('value_classification', 'Unknown')
                timestamp = current.get('timestamp', '')

                # Calculate trend
                trend = "stable"
                if len(historical) > 0:
                    prev_value = int(historical[0].get('value', current_value))
                    change = current_value - prev_value
                    if change > 5:
                        trend = "increasing"
                    elif change < -5:
                        trend = "decreasing"

                # Format the sentiment data for the LLM
                sentiment_text = f"Crypto Market Sentiment Analysis for {symbol}:\n\n"
                sentiment_text += f"**Note:** This analysis uses the overall crypto market Fear & Greed Index, "
                sentiment_text += f"which reflects general market sentiment rather than {symbol}-specific social data.\n\n"

                sentiment_text += f"**Current Market Sentiment:** {current_value}/100 - {current_classification}\n"
                sentiment_text += f"**Trend:** {trend.capitalize()}\n\n"

                # Interpret the Fear & Greed Index
                sentiment_text += f"**Fear & Greed Scale:**\n"
                sentiment_text += f"- 0-24: Extreme Fear (potential buying opportunity)\n"
                sentiment_text += f"- 25-49: Fear (cautious sentiment)\n"
                sentiment_text += f"- 50-74: Greed (bullish sentiment)\n"
                sentiment_text += f"- 75-100: Extreme Greed (potential correction risk)\n\n"

                # Add interpretation based on current value
                sentiment_text += f"**Current Market Analysis:**\n"
                if current_value <= 24:
                    sentiment_text += f"- ⚠️ **Extreme Fear** - Market participants are very worried. "
                    sentiment_text += f"This could indicate a potential buying opportunity, but verify fundamentals.\n"
                    sentiment_text += f"- High fear often precedes market bottoms.\n"
                    sentiment_text += f"- Be cautious of further downside, but consider DCA strategies.\n"
                elif current_value <= 49:
                    sentiment_text += f"- **Fear** - Market sentiment is cautious and risk-averse.\n"
                    sentiment_text += f"- Prices may be suppressed due to negative sentiment.\n"
                    sentiment_text += f"- Good time to research fundamentals and accumulate quality assets.\n"
                elif current_value <= 74:
                    sentiment_text += f"- **Greed** - Market sentiment is bullish and optimistic.\n"
                    sentiment_text += f"- Prices may be inflated due to positive sentiment.\n"
                    sentiment_text += f"- Consider taking some profits if you're overexposed.\n"
                else:
                    sentiment_text += f"- ⚠️ **Extreme Greed** - Market is very euphoric. High FOMO risk.\n"
                    sentiment_text += f"- This often precedes market tops and corrections.\n"
                    sentiment_text += f"- Consider reducing exposure and protecting profits.\n"

                # Add trend analysis
                if trend == "increasing":
                    sentiment_text += f"- Sentiment is improving - Market confidence is building.\n"
                elif trend == "decreasing":
                    sentiment_text += f"- Sentiment is deteriorating - Market confidence is weakening.\n"

                # Add historical context
                if len(historical) >= 6:
                    week_ago_value = int(historical[5].get('value', current_value))
                    week_change = current_value - week_ago_value
                    sentiment_text += f"\n**7-Day Trend:** {week_change:+d} points "
                    if week_change > 10:
                        sentiment_text += "(Strong shift towards greed)\n"
                    elif week_change < -10:
                        sentiment_text += "(Strong shift towards fear)\n"
                    else:
                        sentiment_text += "(Relatively stable)\n"

                # Add disclaimer
                sentiment_text += f"\n**How this applies to {symbol}:**\n"
                sentiment_text += f"The Fear & Greed Index reflects overall market sentiment. "
                sentiment_text += f"{symbol} is likely influenced by this general market mood, but may also have "
                sentiment_text += f"coin-specific factors. Use this as a contextual indicator alongside other analysis.\n"

                return sentiment_text

            else:
                return f"No sentiment data available from Alternative.me API. The service might be temporarily unavailable."

        elif response.status_code == 404:
            return f"Alternative.me API endpoint not found. The API structure may have changed."

        elif response.status_code == 429:
            return f"Rate limit exceeded for Alternative.me API. Please try again later."

        else:
            return f"Failed to fetch market sentiment from Alternative.me API. Status code: {response.status_code}."

    except requests.exceptions.Timeout:
        return f"Request to Alternative.me API timed out. Please try again."

    except requests.exceptions.RequestException as e:
        return f"Error connecting to Alternative.me API: {str(e)}"

    except Exception as e:
        return f"Unexpected error fetching market sentiment: {str(e)}"
