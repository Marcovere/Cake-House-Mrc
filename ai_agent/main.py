import os
from src.product_finder.product import get_trending_products, generate_affiliate_link
from src.content_creator.creator import generate_script, configure_api_key
from src.video_editor.editor import create_video_with_text
from src.social_media_poster.poster import post_to_social_media

def main():
    """
    Main function to run the AI agent.
    """
    # 1. Get trending products
    products = get_trending_products()
    if not products:
        print("No trending products found.")
        return

    product = products[0]
    product_name = product.get("name")
    product_description = product.get("description")
    product_id = product.get("id")

    print(f"Trending product: {product_name}")

    # 2. Generate affiliate link
    affiliate_link = generate_affiliate_link(product_id)
    print(f"Generated affiliate link: {affiliate_link}")

    # 3. Configure and generate script
    api_key = os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("The GOOGLE_API_KEY environment variable is not set.")

    configure_api_key(api_key)
    script = generate_script(product_name, product_description)
    print(f"Generated script:\n{script}")

    # 4. Create video
    video_path = "output.mp4"
    create_video_with_text(script, video_path)
    print(f"Video created at: {video_path}")

    # 5. Post to social media
    caption = f"🔥 Must-Have Gadget! Get yours before it sells out 👉 {affiliate_link} #trending #tech #gadgets #musthave"
    post_to_social_media(video_path, caption, affiliate_link)

if __name__ == '__main__':
    main()
