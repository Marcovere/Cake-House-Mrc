from moviepy.editor import *
import os

def create_motivational_video(quote, output_path, background_path, voiceover_path=None, music_path=None, brand_text="Daily Motivation by Jules"):
    """
    Creates a motivational video with a quote, background, voiceover, and music.
    The video is formatted for YouTube Shorts (1080x1920).
    """
    # Determine if the background is an image or a video
    if background_path.lower().endswith(('.png', '.jpg', '.jpeg')):
        background_clip = ImageClip(background_path).set_duration(10) # Default duration for image
    else:
        background_clip = VideoFileClip(background_path)

    duration = background_clip.duration

    if voiceover_path and os.path.exists(voiceover_path):
        voiceover_clip = AudioFileClip(voiceover_path)
        duration = voiceover_clip.duration
        background_clip = background_clip.set_duration(duration)
    else:
        voiceover_clip = None


    # Resize and crop background to fit shorts format (1080x1920)
    # First, resize to fill height
    resized_clip = background_clip.resize(height=1920)
    # Then, crop to center
    cropped_clip = resized_clip.crop(x_center=resized_clip.w/2, width=1080)


    # Create text clip for the quote
    quote_clip = TextClip(quote,
                          fontsize=80,
                          color='white',
                          font='Arial-Bold', # A more stylish font
                          size=(900, None), # 80% of 1080 width
                          method='caption').set_position('center').set_duration(duration)

    # Add fade in and fade out effect to the quote
    quote_clip = quote_clip.fadein(1).fadeout(1)

    # Create branding text clip
    brand_clip = TextClip(brand_text,
                          fontsize=40,
                          color='white',
                          font='Arial',
                          ).set_position(('center', 0.85), relative=True).set_duration(duration)

    # Composite video clips
    final_video = CompositeVideoClip([cropped_clip, quote_clip, brand_clip], size=(1080, 1920))

    # Add audio
    audio_clips = []
    if voiceover_clip:
        audio_clips.append(voiceover_clip)

    if music_path and os.path.exists(music_path):
        music_clip = AudioFileClip(music_path).volumex(0.2) # Lower music volume
        if music_clip.duration > duration:
            music_clip = music_clip.subclip(0, duration)
        else:
            music_clip = music_clip.fx(vfx.loop, duration=duration)
        audio_clips.append(music_clip)

    if audio_clips:
        final_audio = CompositeAudioClip(audio_clips)
        final_video = final_video.set_audio(final_audio)

    final_video.write_videofile(output_path, fps=24, codec='libx264', audio_codec='aac')


def create_image_with_quote(quote, output_path, background_image_path, brand_text="Daily Motivation by Jules"):
    """
    Creates an image with a quote overlaid on a background.
    """
    background_clip = ImageClip(background_image_path)

    # Create text clip for the quote
    quote_clip = TextClip(quote,
                          fontsize=80,
                          color='white',
                          font='Arial-Bold',
                          size=(background_clip.w * 0.9, None),
                          method='caption').set_position('center')

    # Create branding text clip
    brand_clip = TextClip(brand_text,
                          fontsize=40,
                          color='white',
                          font='Arial'
                          ).set_position(('center', 0.85), relative=True)

    # Composite video clips
    final_image = CompositeVideoClip([background_clip, quote_clip, brand_clip])
    final_image.save_frame(output_path)
