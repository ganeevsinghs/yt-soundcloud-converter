#!/usr/bin/env python3
import sys
import re
from pathlib import Path

try:
    from yt_dlp import YoutubeDL
except Exception as import_error:
    print("yt-dlp is not installed. Install dependencies first: `pip install -r requirements.txt`.")
    print(f"Details: {import_error}")
    sys.exit(1)


SCRIPT_DIR = Path(__file__).resolve().parent
AUDIOS_DIR = SCRIPT_DIR / "AUDIOS"
VIDEOS_DIR = SCRIPT_DIR / "VIDEOS"

# Create directories
AUDIOS_DIR.mkdir(parents=True, exist_ok=True)
VIDEOS_DIR.mkdir(parents=True, exist_ok=True)


YOUTUBE_REGEX = re.compile(r"(youtu\.be/|youtube\.com/)", re.IGNORECASE)
SOUNDCLOUD_REGEX = re.compile(r"soundcloud\.com/", re.IGNORECASE)


def is_youtube(url: str) -> bool:
    return bool(YOUTUBE_REGEX.search(url))


def is_soundcloud(url: str) -> bool:
    return bool(SOUNDCLOUD_REGEX.search(url))


def is_playlist(url: str) -> bool:
    """Check if URL is a playlist."""
    playlist_indicators = [
        "playlist?list=",  # YouTube playlist
        "&list=",          # YouTube playlist in query
        "/sets/",          # SoundCloud playlist
        "/playlists/",     # SoundCloud playlist
    ]
    return any(indicator in url.lower() for indicator in playlist_indicators)


def get_playlist_name(url: str, ydl) -> str:
    """Extract playlist name for folder creation."""
    try:
        info = ydl.extract_info(url, download=False)
        if 'title' in info:
            # Clean filename for folder creation
            playlist_name = "".join(c for c in info['title'] if c.isalnum() or c in (' ', '-', '_')).rstrip()
            return playlist_name[:50]  # Limit length
        return "Unknown_Playlist"
    except:
        return "Unknown_Playlist"


def cleanup_temp_files():
    """Remove temporary files created during download process."""
    import glob
    import os
    
    # Remove temporary thumbnail files from both AUDIOS and VIDEOS directories (including playlist subfolders)
    temp_patterns = [
        str(AUDIOS_DIR / "*.webp"),
        str(AUDIOS_DIR / "*.jpg"),
        str(AUDIOS_DIR / "*.png"),
        str(AUDIOS_DIR / "*.info.json"),
        str(AUDIOS_DIR / "*.description"),
        str(VIDEOS_DIR / "*.webp"),
        str(VIDEOS_DIR / "*.jpg"),
        str(VIDEOS_DIR / "*.png"),
        str(VIDEOS_DIR / "*.info.json"),
        str(VIDEOS_DIR / "*.description"),
    ]
    
    # Add patterns for playlist subfolders
    for playlist_dir in AUDIOS_DIR.glob("*"):
        if playlist_dir.is_dir():
            temp_patterns.extend([
                str(playlist_dir / "*.webp"),
                str(playlist_dir / "*.jpg"),
                str(playlist_dir / "*.png"),
                str(playlist_dir / "*.info.json"),
                str(playlist_dir / "*.description"),
            ])
    
    for playlist_dir in VIDEOS_DIR.glob("*"):
        if playlist_dir.is_dir():
            temp_patterns.extend([
                str(playlist_dir / "*.webp"),
                str(playlist_dir / "*.jpg"),
                str(playlist_dir / "*.png"),
                str(playlist_dir / "*.info.json"),
                str(playlist_dir / "*.description"),
            ])
    
    # Clean up all temporary files
    cleaned_count = 0
    for pattern in temp_patterns:
        for temp_file in glob.glob(pattern):
            try:
                os.remove(temp_file)
                cleaned_count += 1
            except OSError:
                pass  # File might already be removed or in use
    
    if cleaned_count > 0:
        print(f"🧹 Cleaned up {cleaned_count} temporary files")


def prompt_yt_mode() -> str:
    """Return 'v' for video or 'a' for audio. Default is audio."""
    while True:
        choice = input("Download as video or audio? [v/a] (default: a): ").strip().lower()
        if choice in ("v", "video"):
            return "v"
        if choice in ("a", "audio", ""):
            return "a"
        print("Please enter 'v' for video or 'a' for audio.")


def build_common_opts(content_type="audio", playlist_folder=None) -> dict:
    # Keep filenames reasonable length; include ID to avoid clashes
    if content_type == "video":
        if playlist_folder:
            output_template = str(VIDEOS_DIR / playlist_folder / "%(title).200s [%(id)s].%(ext)s")
        else:
            output_template = str(VIDEOS_DIR / "%(title).200s [%(id)s].%(ext)s")
    else:
        if playlist_folder:
            output_template = str(AUDIOS_DIR / playlist_folder / "%(title).200s [%(id)s].%(ext)s")
        else:
            output_template = str(AUDIOS_DIR / "%(title).200s [%(id)s].%(ext)s")
    
    return {
        "outtmpl": output_template,
        "ignoreerrors": True,
        "restrictfilenames": False,
        "noprogress": False,
        "concurrent_fragment_downloads": 4,
        "retries": 10,
        # Leave playlist handling to yt-dlp defaults (downloads all if URL is a playlist)
        "writethumbnail": True,  # Always save thumbnail/cover art
        "writesubtitles": False,
        "writeautomaticsub": False,
    }


def download_url(url: str) -> None:
    url = url.strip()
    if not url:
        print("No URL provided.")
        return

    is_yt = is_youtube(url)
    is_sc = is_soundcloud(url)

    if not (is_yt or is_sc):
        print("Unsupported URL (only YouTube and SoundCloud are supported).")
        return

    # Check if it's a playlist
    is_pl = is_playlist(url)
    
    # For playlists, force audio mode (no video playlists)
    if is_pl:
        mode = "a"
        print("🎵 Playlist detected - automatically downloading as audio")
    else:
        mode = "a"
        if is_yt:
            mode = prompt_yt_mode()

    # Create playlist folder if needed
    playlist_folder = None
    if is_pl:
        with YoutubeDL({"quiet": True}) as ydl:
            playlist_folder = get_playlist_name(url, ydl)
            # Playlists always go to AUDIOS directory
            playlist_dir = AUDIOS_DIR / playlist_folder
            playlist_dir.mkdir(parents=True, exist_ok=True)
            print(f"📁 Creating playlist folder: {playlist_folder}")

    if is_sc:
        # SoundCloud is audio-only; grab the best available audio without re-encoding
        opts = build_common_opts("audio", playlist_folder)
        opts.update({
            "format": "bestaudio/best",
            "writethumbnail": True,  # Only enable thumbnail for embedding
        })
        # Add post-processors for audio: convert to MP3 and embed thumbnail
        opts["postprocessors"] = [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192"  # 192kbps MP3 quality
            },
            {
                "key": "EmbedThumbnail",  # Embed thumbnail as MP3 cover art
            }
        ]
    elif is_yt and mode == "v":
        # Best video + best audio with merging (requires ffmpeg for maximal quality)
        opts = build_common_opts("video", playlist_folder)
        opts.update({
            # Prioritize MP4 with H.264 codec for maximum QuickTime compatibility
            "format": "bestvideo[ext=mp4][vcodec^=avc1][height<=1080]+bestaudio[ext=m4a]/bestvideo[ext=mp4][height<=1080]+bestaudio[ext=m4a]/best[ext=mp4][height<=1080]/best[height<=1080]",
        })
        # For video: only embed thumbnail, no audio conversion
        opts["postprocessors"] = [
            {
                "key": "EmbedThumbnail",  # Embed thumbnail as video cover art
            }
        ]
    else:
        # YouTube audio-only: download the best audio stream without re-encoding
        opts = build_common_opts("audio", playlist_folder)
        opts.update({
            "format": "bestaudio/best",
        })
        # Add post-processors for audio: convert to MP3 and embed thumbnail
        opts["postprocessors"] = [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192"  # 192kbps MP3 quality
            },
            {
                "key": "EmbedThumbnail",  # Embed thumbnail as MP3 cover art
            }
        ]
    
    # Add additional options for better playlist handling
    if is_pl:
        opts.update({
            "ignoreerrors": True,  # Continue downloading even if some tracks fail
            "extract_flat": False,  # Get full metadata for each track
            "format": "bestaudio/best",  # Force best audio for playlists
        })

    # Show which directory files will be saved to
    if is_pl:
        print(f"\n📥 Downloading playlist to: {AUDIOS_DIR}/{playlist_folder}\n")
        print("🎵 Playlist mode: All tracks will be downloaded as MP3 with embedded artwork")
    else:
        if is_yt and mode == "v":
            print(f"\nSaving video to: {VIDEOS_DIR}\n")
            print("Note: Downloaded videos prioritize H.264 MP4 for QuickTime compatibility")
            print("      If you still get errors, use VLC, IINA, or mpv instead")
        else:
            print(f"\nSaving audio to: {AUDIOS_DIR}\n")
    
    with YoutubeDL(opts) as ydl:
        ydl.download([url])
    
    # Clean up any temporary files (like .webp thumbnails) after embedding
    if is_sc or is_pl:
        cleanup_temp_files()


def main() -> None:
    if len(sys.argv) > 1:
        # Allow passing URL(s) as arguments
        for raw in sys.argv[1:]:
            download_url(raw)
        return

    # Interactive mode
    try:
        while True:
            raw_url = input("Paste a YouTube or SoundCloud URL (or press Enter to quit): ").strip()
            if not raw_url:
                break
            download_url(raw_url)
    except KeyboardInterrupt:
        print("\nCancelled.")


if __name__ == "__main__":
    main()


