import os
from src.content_creator.creator import generate_quote, configure_api_key
from src.video_editor.editor import create_motivational_video, create_image_with_quote
from src.youtube_uploader.uploader import get_authenticated_service, upload_video
from src.voiceover_generator.generator import create_voiceover
from src.stock_media_finder.finder import get_background_media

def main():
    """
    Main function to run the AI agent for creating and uploading motivational content.
    """
    # 1. Configure API Keys
    google_api_key = os.environ.get("GOOGLE_API_KEY")
    if not google_api_key:
        raise ValueError("The GOOGLE_API_KEY environment variable is not set.")
    configure_api_key(google_api_key)

    pexels_api_key = os.environ.get("PEXELS_API_KEY")
    if not pexels_api_key:
        raise ValueError("The PEXELS_API_KEY environment variable is not set.")

    # 2. Generate Quote
    quote = generate_quote()
    print(f"Generated quote:\n{quote}")

    # 3. Create Voiceover
    if not os.path.exists("assets"):
        os.makedirs("assets")
    voiceover_path = "assets/voiceover.mp3"
    create_voiceover(quote, voiceover_path)
    print(f"Voiceover created at: {voiceover_path}")

    # 4. Get Background Media
    background_video_path = "assets/background.mp4"
    background_image_path = "assets/background.jpg"
    get_background_media(pexels_api_key, "nature", background_video_path, background_image_path)
    print(f"Background media downloaded to: {background_video_path} and {background_image_path}")

    # 5. Create Motivational Video
    video_output_path = "output.mp4"
    # Background music is optional, so we'll pass None if it doesn't exist.
    music_path = "assets/music.mp3" if os.path.exists("assets/music.mp3") else None
    create_motivational_video(quote, video_output_path, background_video_path, voiceover_path, music_path)
    print(f"Motivational video created at: {video_output_path}")

    # 6. Create Image with Quote
    image_output_path = "output.jpg"
    create_image_with_quote(quote, image_output_path, background_image_path)
    print(f"Quote image created at: {image_output_path}")

    # 7. Upload Video to YouTube
    youtube = get_authenticated_service()
    title = "Motivational Quote of the Day | #Shorts"
    description = "Daily dose of motivation and inspiration. Subscribe for your daily push 💪✨ #motivation #inspiration #quotes #shorts"
    tags = ["motivation", "inspiration", "success", "mindset", "quotes", "life", "positivity", "shorts"]
    upload_video(youtube, video_output_path, title, description, "28", tags)

if __name__ == '__main__':
    main()
