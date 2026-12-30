import pandas as pd

def calculate_analytics(prices):
    prices = pd.Series(prices)
    average_market_price = prices.mean()
    minimum_market_price = prices.min()
    maximum_market_price = prices.max()
    earliest_market_price = prices.iloc[0]
    latest_market_price = prices.iloc[-1]
    absolute_price_change = latest_market_price - earliest_market_price
    number_of_observations = prices.count()

    if earliest_market_price == 0:
        percentage_price_change = None
    else:
        percentage_price_change = (absolute_price_change / earliest_market_price) * 100

    analytics = {
        "average_price": float(average_market_price),
        "minimum_price": float(minimum_market_price),
        "maximum_price": float(maximum_market_price),
        "latest_price": float(latest_market_price),
        "absolute_change": float(absolute_price_change),
        "percentage_change": float(percentage_price_change) if percentage_price_change is not None else None,
        "observations": int(number_of_observations)
    }
    return analytics
