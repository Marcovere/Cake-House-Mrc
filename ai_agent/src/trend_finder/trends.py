from pytrends.request import TrendReq

def get_trending_searches(country='US'):
    """
    Gets the daily trending searches from Google Trends for a specific country.

    Args:
        country (str): The country to get the trending searches from.

    Returns:
        list: A list of the daily trending searches.
    """
    pytrends = TrendReq(hl='en-US', tz=360)
    trending_searches = pytrends.trending_searches(pn=country.lower())
    return trending_searches[0].tolist()

if __name__ == '__main__':
    trends = get_trending_searches()
    print(trends)
