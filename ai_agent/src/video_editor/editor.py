from moviepy.editor import *

def create_video_with_text(script, output_path, background_video_path=None):
    """
    Creates a video with text overlays from a script.

    Args:
        script (str): The script to use for the text overlays.
        output_path (str): The path to save the output video to.
        background_video_path (str, optional): The path to the background video.
            If not provided, a black background will be used.
    """
    if background_video_path:
        video = VideoFileClip(background_video_path)
    else:
        # Calculate the duration of the video based on the number of lines in the script
        duration = len(script.split('\n')) * 2
        video = ColorClip(size=(1280, 720), color=[0, 0, 0], duration=duration)

    # Create a list of text clips
    text_clips = []
    for line in script.split('\n'):
        text_clip = TextClip(line, fontsize=70, color='white')
        text_clip = text_clip.set_pos('center').set_duration(2)
        text_clips.append(text_clip)

    # Concatenate the text clips
    final_text_clip = concatenate_videoclips(text_clips, method="compose")

    # Overlay the text on the video
    result = CompositeVideoClip([video, final_text_clip])
    result.write_videofile(output_path, fps=24)

if __name__ == '__main__':
    script = "This is a test script.\nIt has multiple lines.\nAnd it will be overlaid on a video."
    create_video_with_text(script, "test_video.mp4")
