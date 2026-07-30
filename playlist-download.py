# playlist\audio\PlayList-Name-From-Youtube\Video-Name-From-Youtube1.mp4
# playlist\audio\PlayList-Name-From-Youtube\Video-Name-From-Youtube2.mp4
# custom-folder-name\video\PlayList-Name-From-Youtube-OR-custom-name\Video-Name-From-Youtube1.mp4
# custom-folder-name\video\PlayList-Name-From-Youtube-OR-custom-name\Video-Name-From-Youtube2.mp4

import os
from pytube import YouTube, Playlist

def download_playlist(url, output_folder='playlists', choice='v', audio_quality='highest', video_quality='highest'):
    try:
        playlist = Playlist(url)

        # Prompt user for playlist title if not provided
        playlist_title = input("Enter the playlist title (if not provided it will saved by playlist title of YouTube): ").strip() or playlist.title

        # Create the output folder for the playlist if it doesn't exist
        subfolder_name = 'audio' if choice.lower() == 'a' else 'video'
        playlist_folder = os.path.join(output_folder, subfolder_name, playlist_title)
        if not os.path.exists(playlist_folder):
            os.makedirs(playlist_folder)

        for video in playlist.video_urls:
            download_and_convert(video, playlist_folder, choice, audio_quality, video_quality)

    except Exception as e:
        print(f'Error: {e}')

def download_and_convert(url, output_folder='downloads', choice='v', audio_quality='highest', video_quality='highest'):
    try:
        yt = YouTube(url)
        video_title = yt.title

        # Check if the video already exists in the folder
        if os.path.exists(os.path.join(output_folder, f"{video_title}.mp4")):
            print(f'Skipping {video_title} as it already exists in the folder.')
            return

        # Prompt user to choose between audio and video
        if choice.lower() == 'a':
            audio_stream = yt.streams.filter(only_audio=True, abr=audio_quality, file_extension='mp4').first()
            extension = 'mp3'
        elif choice.lower() == 'v':
            # Prompt user to choose video quality
            video_stream = yt.streams.filter(file_extension='mp4', res=video_quality).first()
            extension = 'mp4'
        else:
            print("Invalid choice. Please enter 'a' or 'v'.")
            return

        # Download the video or audio
        if choice.lower() == 'a':
            audio_stream.download(output_folder)
            output_file = os.path.join(output_folder, f"{video_title}.{extension}")
        elif choice.lower() == 'v':
            video_stream.download(output_folder)
            output_file = os.path.join(output_folder, f"{video_title}_{video_stream.resolution}.{extension}")

        print(f'Successfully downloaded: {output_file}')

    except Exception as e:
        print(f'Error: {e}')

if __name__ == "__main__":
    playlist_url = input("Enter YouTube playlist URL: ")
    # ex: studies, codes...
    output_folder = input("Enter the parent folder name to save the playlists (press Enter for default 'playlists'): ").strip() or 'playlists'
    choice = input("Do you want to download 'audio' or 'video' (Enter 'a' or 'v'): ").strip().lower()

    if choice.lower() == 'a':
        audio_quality = input("Enter the audio quality (e.g., 128kbps, 192kbps) (press Enter for default 'highest'): ").strip()
        download_playlist(playlist_url, output_folder, choice, audio_quality=audio_quality)
    elif choice.lower() == 'v':
        video_quality = input("Enter the video quality (e.g., 720p, 1080p) (press Enter for default 'highest'): ").strip()
        download_playlist(playlist_url, output_folder, choice, video_quality=video_quality)
    else:
        print("Invalid choice. Please enter 'audio' or 'video'.")
