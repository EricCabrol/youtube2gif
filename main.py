import yt_dlp
import argparse
import os
from moviepy.video.io.VideoFileClip import VideoFileClip
from yt_dlp.extractor.youtube import YoutubeIE


def download_video(url: str, output_path: str = "video.mp4") -> str:
    ydl_opts = {
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]',
        'outtmpl': output_path,
        'overwrites': True,  # sinon yt-dlp garde le fichier existant
        'js_runtimes': {'node': {}},  # par défaut yt-dlp ne cherche que deno
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    return output_path


def convert_to_gif(video_path: str, start: float, end: float, width: int = 800, output: str = "my_animation.gif") -> str:
    with VideoFileClip(video_path) as clip:
        subclip = clip.subclipped(start, end).resized(width=width)
        subclip.write_gif(output, fps=10)
    return output

def ask_for_download(video_path: str) -> bool:
    if os.path.exists(video_path):
        answer = input(f"'{video_path}' already exists. Re-download? [y/N] ").strip().lower()
        return answer == "y"
    return True


def main():
    parser = argparse.ArgumentParser(description="Download a YouTube video and convert a segment to GIF")
    parser.add_argument("url", help="YouTube URL")
    parser.add_argument("--start", type=float, default=0, help="Start time in seconds (default: 0)")
    parser.add_argument("--end", type=float, default=5, help="End time in seconds (default: 5)")
    parser.add_argument("--width", type=int, default=800, help="Output GIF width (default: 800)")
    parser.add_argument("--output", default="my_animation.gif", help="Output file name (default: my_animation.gif)")
    args = parser.parse_args()

    video_path = f"{YoutubeIE.extract_id(args.url)}.mp4"  # un cache par vidéo
    if ask_for_download(video_path):
        download_video(args.url, video_path)

    convert_to_gif(video_path, args.start, args.end, args.width, args.output)


if __name__ == "__main__":
    main()
