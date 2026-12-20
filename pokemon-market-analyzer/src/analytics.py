def calculate_analytics(prices):
    average_market_price = sum(prices)/len(prices)
    minimum_market_price = min(prices)
    maximum_market_price = max(prices)
    earliest_market_price = prices[0]
    latest_market_price = prices[-1]
    absolute_price_change = latest_market_price - earliest_market_price
    number_of_observations = len(prices)

    if earliest_market_price == 0:
        percentage_price_change = None
    else:
        percentage_price_change = (absolute_price_change / earliest_market_price) * 100

    analytics = {
        "average_price": average_market_price,
        "minimum_price": minimum_market_price,
        "maximum_price": maximum_market_price,
        "latest_price": latest_market_price,
        "absolute_change": absolute_price_change,
        "percentage_change": percentage_price_change,
        "observations": number_of_observations
    }
    return analytics