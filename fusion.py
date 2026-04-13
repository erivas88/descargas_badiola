import yt_dlp
import os

url = "https://cdn.videocast.emeritus.org/mh_default_org/engage-player/8af673e9-0b02-4a6e-86bd-cf9f3042e5ed/8133a174-6083-4ba9-b324-45f313722508/Santander_OpenAcademy_English_Audio_22.m3u8"

ydl_opts = {
    'format': 'bestaudio/best',
    'outtmpl': 'audio.%(ext)s',

    # 🔥 headers clave (evita 403)
    'http_headers': {
        'User-Agent': 'Mozilla/5.0',
        'Referer': 'https://videocast.emeritus.org/'
    },

    # 🔥 post-proceso → convierte a MP3 automáticamente
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '192',
    }],
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])

print("✅ Audio descargado y convertido a MP3")