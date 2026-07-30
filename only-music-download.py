from pytubefix import YouTube
import os
import re
from tabulate import tabulate

def clean_filename(title):
    title = re.sub(r'[<>:"/\\|?*]', '', title)
    title = re.sub(r'\s+', ' ', title).strip()[:80]
    return title

def download_audio_batch(songs_list, output_folder='music', log_file='failed_downloads.txt'):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    failed_songs = []
    print(f"Processing {len(songs_list)} songs → ./{output_folder}/\n")
    
    successful = skipped = failed = 0
    
    for song in songs_list:
        number = song['number']
        title = song['title']
        url = song['youtube_url']
        
        url = re.sub(r'^\[https?://', 'https://', url)
        url = re.sub(r'\]\(https?://', 'https://', url)
        url = re.sub(r'\]$', '', url).strip()
        
        safe_title = clean_filename(title)
        output_file = os.path.join(output_folder, f"{number:02d} - {safe_title}.mp3")
        
        if os.path.exists(output_file):
            print(f"[{number:2d}/44] ⏭️  SKIPPED: {os.path.basename(output_file)}")
            skipped += 1
            continue
        
        try:
            print(f"[{number:2d}/44] 📥 {title[:50]}...")
            yt = YouTube(url)
            audio_stream = yt.streams.get_audio_only()
            
            if not audio_stream:
                raise Exception("No audio stream")
            
            temp_file = audio_stream.download(output_path='', filename=f'temp_{number}.%(ext)s')
            os.rename(temp_file, output_file)
            
            print(f"  ✅ {os.path.basename(output_file)}")
            successful += 1
            
        except Exception as e:
            failed_songs.append({
                'Number': number,
                'Title': title[:60],
                'URL': url,
                'Error': str(e)[:50]
            })
            print(f"  ❌ {str(e)[:60]}...")
            failed += 1
        
        print()
    

    if failed_songs:
        with open(log_file, 'w', encoding='utf-8') as f:
            f.write("FAILED SONGS - COPY URLs TO RETRY:\n\n")
            for song in failed_songs:
                f.write(f"{song['Number']}. {song['Title']}\n")
                f.write(f"URL: {song['URL']}\n\n")
    

    print("=" * 70)
    print(f"🎵 SUMMARY: {successful} NEW ↓ | {skipped} SKIPPED ↗️ | {failed} FAILED ❌")
    print(f"📁 Total MP3s in ./music/: {len([f for f in os.listdir(output_folder) if f.endswith('.mp3')])}")
    
    if failed_songs:
        print("\n❌ FAILED SONGS:")
        print(tabulate(failed_songs, headers='keys', tablefmt='grid'))
        print(f"\n📄 Full failed list saved: ./{log_file}")
    else:
        print("\n✅ ALL SUCCESSFUL! 🎉")
    
    print("=" * 70)
if __name__ == "__main__":
  sample_json = [
    {"number": 1, "title": "", "youtube_url": "", "lyrical_title": ""}
  ]

  download_audio_batch(sample_json)