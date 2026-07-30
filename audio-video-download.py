from yt_dlp import YoutubeDL
import os
import re
def safe_name(name):
    return re.sub(r'[<>:"/\\|?*]', '_', name)
def download_and_convert(url, output_folder='downloads', choice='v', audio_quality='highest', video_quality='highest'):
    try:
        if not os.path.exists(output_folder):
            os.makedirs(output_folder)
        with YoutubeDL({'quiet': True, 'no_warnings': True}) as ydl:
            info = ydl.extract_info(url, download=False)
        title = safe_name(info.get('title', 'download'))
        if choice.lower() == 'a':
            for ext in ('mp4', 'm4a', 'webm', 'mp3'):
                old_file = os.path.join(output_folder, f'{title}.{ext}')
                if os.path.exists(old_file):
                    os.remove(old_file)
            ydl_opts = {
                'format': 'bestaudio/best' if not audio_quality or audio_quality.lower() == 'highest' else f"bestaudio[abr<={audio_quality.replace('kbps', '').strip()}]/bestaudio/best",
                'outtmpl': os.path.join(output_folder, f'{title}.%(ext)s'),
                'quiet': True,
                'no_warnings': True
            }
            with YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            print(f"Successfully downloaded audio: {os.path.join(output_folder, title)}")
        elif choice.lower() == 'v':
            for ext in ('mp4', 'mkv', 'webm'):
                old_file = os.path.join(output_folder, f'{title}.{ext}')
                if os.path.exists(old_file):
                    os.remove(old_file)
            ydl_opts = {
                'format': 'bestvideo+bestaudio/best' if not video_quality or video_quality.lower() == 'highest' else f"bestvideo[height<={video_quality.replace('p', '').strip()}]+bestaudio/best[height<={video_quality.replace('p', '').strip()}]",
                'merge_output_format': 'mp4',
                'outtmpl': os.path.join(output_folder, f'{title}.%(ext)s'),
                'quiet': True,
                'no_warnings': True
            }
            with YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            print(f"Successfully downloaded video: {os.path.join(output_folder, title)}")
        else:
            print("Invalid choice. Please enter 'a' or 'v'.")
    except Exception as e:
        print(f"Error: {e}")
if __name__ == "__main__":
    video_url = input("Enter YouTube video URL: ").strip()
    choice = input("Do you want to download 'audio' or 'video' (Enter 'a' or 'v'): ").strip().lower()
    output_folder = input("Enter folder path (press Enter for default 'downloads'): ").strip() or 'downloads'
    if choice == 'a':
        audio_quality = input("Enter audio quality (e.g., 128kbps) or press Enter for highest: ").strip() or 'highest'
        download_and_convert(video_url, output_folder, choice, audio_quality=audio_quality)
    elif choice == 'v':
        video_quality = input("Enter video quality (e.g., 720p) or press Enter for highest: ").strip() or 'highest'
        download_and_convert(video_url, output_folder, choice, video_quality=video_quality)
    else:
        print("Invalid choice. Please enter 'a' or 'v'.")