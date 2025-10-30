from pexels_api import API
import os
import requests

def get_background_media(api_key, query, video_output_path, image_output_path):
    """
    Searches for a video and an image on Pexels and downloads them.

    Args:
        api_key (str): Your Pexels API key.
        query (str): The search query.
        video_output_path (str): The path to save the downloaded video.
        image_output_path (str): The path to save the downloaded image.
    """
    api = API(api_key)

    # Get video
    api.search_videos(query, page=1, results_per_page=1)
    videos = api.get_videos()
    if not videos:
        raise Exception("No videos found for the given query.")
    video_url = videos[0].video_files[0].link

    # Download the video
    response = requests.get(video_url)
    response.raise_for_status()
    with open(video_output_path, 'wb') as f:
        f.write(response.content)

    # Get image
    api.search_photos(query, page=1, results_per_page=1)
    photos = api.get_photos()
    if not photos:
        raise Exception("No photos found for the given query.")
    image_url = photos[0].src['original']

    # Download the image
    response = requests.get(image_url)
    response.raise_for_status()
    with open(image_output_path, 'wb') as f:
        f.write(response.content)


if __name__ == '__main__':
    api_key = os.environ.get("PEXELS_API_KEY")
    if not api_key:
        raise ValueError("The PEXELS_API_KEY environment variable is not set.")

    if not os.path.exists("assets"):
        os.makedirs("assets")

    get_background_media(api_key, "nature", "assets/background.mp4", "assets/background.jpg")
