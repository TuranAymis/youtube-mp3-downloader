cd C:\Users\Turan\Desktop\Yazılım\Python\youtube-mp3-downloader

python -m venv venv

Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process

venv\Scripts\activate

pip install yt-dlp

(FFmpeg yüklü değilse) choco install ffmpeg veya ffmpeg.org üzerinden kur

playlist.txt içeriğini hazırla

converter.py ile JSON oluştur
python converter.py
Çıktı: songs.json

downloader.py ile mp3 indir
python downloader.py

İndirilen dosyalar mp3_indirmeler\ klasöründe