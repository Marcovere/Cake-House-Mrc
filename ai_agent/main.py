import os
from src.trend_finder.trends import get_trending_searches
from src.content_creator.creator import generate_script, configure_api_key
from src.video_editor.editor import create_video_with_text
from src.youtube_uploader.uploader import get_authenticated_service, upload_video

def main():
    """
    Main function to run the AI agent.
    """
    # 1. Get trending searches
    trends = get_trending_searches()
    if not trends:
        print("No trending topics found.")
        return

    topic = trends[0]
    print(f"Trending topic: {topic}")

    # 2. Configure and generate script
    api_key = os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("The GOOGLE_API_KEY environment variable is not set.")

    configure_api_key(api_key)
    script = generate_script(topic)
    print(f"Generated script:\n{script}")

    # 3. Create video
    video_path = "output.mp4"
    create_video_with_text(script, video_path)
    print(f"Video created at: {video_path}")

    # 4. Upload video to YouTube
    # Note: This requires a client_secrets.json file for OAuth 2.0
    youtube = get_authenticated_service()
    upload_video(youtube, video_path, topic, script, "28")

if __name__ == '__main__':
    main()
