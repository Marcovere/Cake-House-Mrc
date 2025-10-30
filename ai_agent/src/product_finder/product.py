def get_trending_products():
    """
    Fetches trending products from e-commerce platforms and generates affiliate links.
    """
    print("Fetching trending products...")
    # This is a mock implementation. In a real application, you would use an API
    # to fetch trending products from a platform like Amazon.
    mock_products = [
        {
            "id": "B08H75RTZ8",
            "name": "Wireless Charging Pad",
            "description": "A sleek and fast wireless charging pad for all your devices. No more tangled cables!",
        }
    ]
    return mock_products

def generate_affiliate_link(product_id):
    """
    Generates an affiliate link for the given product ID.
    """
    print(f"Generating affiliate link for product ID: {product_id}")
    # This is a mock implementation. In a real application, you would use the
    # Amazon Associates API to generate a real affiliate link.
    return f"https://www.amazon.com/dp/{product_id}?tag=YOUR_AMAZON_TAG"
