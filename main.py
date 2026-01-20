import yt_dlp
from moviepy.video.io.VideoFileClip import VideoFileClip

def main():


    # 1. Download the video from YouTube
    url = 'https://www.youtube.com/watch?v=mk-4LUtGIGQ'
    ydl_opts = {
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]',
        'outtmpl': 'video.mp4',
        'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    # 2. Extract the segment and convert to GIF
    with VideoFileClip("video.mp4") as clip:
        subclip = clip.subclipped(19, 24).resized(width=480)
        subclip.write_gif("my_animation.gif", fps=10)



if __name__ == "__main__":
    main()
