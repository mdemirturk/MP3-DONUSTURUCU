"""
YouTube videosunu MP3'e çevirir ve bu dosyanın bulunduğu klasördeki
"indirilen müzik" klasörüne kaydeder.

Gereksinimler:
    pip install yt-dlp
    ffmpeg (sistemde kurulu ve PATH'te olmalı)

Kullanım:
    python youtube_mp3.py                      -> link sorar
    python youtube_mp3.py "https://youtu.be/..."  -> doğrudan indirir
"""

import sys
from pathlib import Path

try:
    import yt_dlp
except ImportError:
    sys.exit("yt-dlp kurulu değil. Şunu çalıştır: pip install yt-dlp")

# Script ile aynı klasörün içindeki "indirilen müzik" klasörü
HEDEF_KLASOR = Path(__file__).resolve().parent / "indirilen müzik"


def indir(url: str) -> None:
    HEDEF_KLASOR.mkdir(exist_ok=True)

    ayarlar = {
        "format": "bestaudio/best",
        "outtmpl": str(HEDEF_KLASOR / "%(title)s.%(ext)s"),
        "noplaylist": True,  # linkte liste olsa bile sadece tek videoyu indirir
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",  # kbps
            }
        ],
    }

    with yt_dlp.YoutubeDL(ayarlar) as ydl:
        ydl.download([url])

    print(f"\n✔ Bitti! Dosya şuraya kaydedildi: {HEDEF_KLASOR}")


def main() -> None:
    if len(sys.argv) > 1:
        urller = sys.argv[1:]
    else:
        urller = []
        while True:
            url = input("YouTube linki (çıkmak için boş bırak): ").strip()
            if not url:
                break
            urller.append(url)
            try:
                indir(url)
            except Exception as hata:
                print(f"✘ Hata: {hata}")
        return

    for url in urller:
        try:
            indir(url)
        except Exception as hata:
            print(f"✘ Hata ({url}): {hata}")


if __name__ == "__main__":
    main()