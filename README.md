# Auto Audio/Video Downloader

A Python-based downloader that automatically downloads high-quality audio and video from YouTube and SoundCloud, with intelligent format selection for maximum compatibility.

## Features

- **YouTube Support**: Download videos (MP4) or audio (MP3) with quality selection
- **SoundCloud Support**: Download tracks as high-quality MP3 with embedded cover art
- **Smart Format Selection**: Automatically chooses the most compatible formats
- **Organized Storage**: Separate folders for AUDIOS and VIDEOS
- **Thumbnail Embedding**: Automatically embeds cover art into audio files
- **No Overwrites**: Each download gets a unique filename with video/audio ID
- **Playlist Support**: Download entire playlists with automatic folder organization

## Prerequisites

- **Python 3.9+**
- **ffmpeg** (required for audio/video processing and merging)

### Installing ffmpeg

**macOS (using Homebrew):**
```bash
brew install ffmpeg
```

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install ffmpeg
```

**Windows:**
Download from [ffmpeg.org](https://ffmpeg.org/download.html) or use Chocolatey:
```bash
choco install ffmpeg
```

## Installation

1. **Clone the repository:**
```bash
git clone <your-repo-url>
cd AUTO_AUDIO
```

2. **Create a virtual environment:**
```bash
python3 -m venv .venv
```

3. **Activate the virtual environment:**
```bash
# macOS/Linux
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

4. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## Usage

### Interactive Mode
Run the downloader and paste URLs when prompted:
```bash
python downloader.py
```

### Direct URL Mode
Download specific URLs directly:
```bash
python downloader.py "https://www.youtube.com/watch?v=..." "https://soundcloud.com/..."
```

### Download Options

#### YouTube Videos
- **Video Mode (v)**: Downloads best MP4 video + audio, merged into single file
- **Audio Mode (a)**: Downloads best audio and converts to 192kbps MP3

#### SoundCloud Tracks
- Automatically downloads as 192kbps MP3 with embedded cover art

#### Playlists (YouTube & SoundCloud)
- **Automatic folder creation** with playlist name
- **All tracks downloaded** as MP3 (192kbps) with embedded cover art
- **Organized storage** in dedicated playlist folders

## Output Structure

```
AUTO_AUDIO/
├── AUDIOS/          # All MP3 audio files
│   ├── Song Title [video_id].mp3
│   ├── Playlist_Name/          # Playlist folders
│   │   ├── Track 1 [id1].mp3
│   │   ├── Track 2 [id2].mp3
│   │   └── ...
│   └── ...
├── VIDEOS/          # All MP4 video files
│   ├── Video Title [video_id].mp4
│   ├── Playlist_Name/          # Playlist folders
│   │   ├── Video 1 [id1].mp4
│   │   ├── Video 2 [id2].mp4
│   │   └── ...
│   └── ...
└── downloader.py
```

## File Naming Convention

- **Format**: `Title [Video_ID].extension`
- **Title**: Truncated to 200 characters for readability
- **Video ID**: Unique identifier to prevent conflicts
- **Extensions**: `.mp3` for audio, `.mp4` for video

## Troubleshooting

### QuickTime Player Compatibility Issues

Some videos may show "media not compatible" errors in QuickTime Player. This happens because:

- **Different codecs**: H.264 works well, VP9/AV1 don't
- **Encoding profiles**: Some profiles aren't QuickTime compatible
- **Resolution**: Very high resolutions often use newer codecs

**Solutions:**
1. **Use recommended players**: VLC, IINA, or mpv
2. **Download lower quality**: The downloader automatically limits to 1080p for better compatibility
3. **Check format**: The downloader prioritizes H.264 MP4 when available

### Common Issues

**"yt-dlp is not installed"**
```bash
pip install -r requirements.txt
```

**"ffmpeg not found"**
Install ffmpeg using the instructions above

**"Permission denied"**
Make sure you have write permissions to the directory

**"No module named 'pathlib'"**
Update to Python 3.4+ (pathlib is included by default)

## Technical Details

### Format Selection Logic

**YouTube Video Mode:**
- Prioritizes H.264 MP4 for maximum compatibility
- Limits to 1080p for better codec support
- Merges best video + best audio streams

**YouTube Audio Mode:**
- Downloads best available audio
- Converts to 192kbps MP3
- Embeds video thumbnail as cover art

**SoundCloud:**
- Downloads best available audio
- Converts to 192kbps MP3
- Embeds track cover art

### Post-Processors

- **FFmpegExtractAudio**: Converts audio to MP3
- **EmbedThumbnail**: Embeds cover art into audio files
- **Automatic cleanup**: Removes temporary files after processing

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve the downloader!

## License

[Add your license here]

## Disclaimer

This tool is for personal use only. Please respect copyright laws and terms of service for the platforms you're downloading from.


