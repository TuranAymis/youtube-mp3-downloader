import yt_dlp
import json
import os

def mp3_indir_ve_kaydet(json_file, hedef_klasor):
    # Hedef klasör yoksa oluştur
    if not os.path.exists(hedef_klasor):
        os.makedirs(hedef_klasor)

    # JSON dosyasını kontrol et ve oku
    if not os.path.exists(json_file):
        print(f"Hata: '{json_file}' bulunamadı. Önce converter.py dosyasını çalıştırdığından emin ol.")
        return

    with open(json_file, 'r', encoding='utf-8') as f:
        sarkilar = json.load(f)

    # yt-dlp ayarları (En iyi ses, MP3 formatı, 192kbps kalite)
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': f'{hedef_klasor}/%(title)s.%(ext)s',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'noplaylist': True,
        'quiet': False,
    }

    # İndirme işlemi
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        for sarki in sarkilar:
            # Eğer şarkı daha önce indiyse atla (kaldığı yerden devam etme özelliği)
            if sarki.get('durum') == 'tamamlandi':
                print(f"\n[ATLANDI] {sarki['isim']} zaten indirilmiş.")
                continue

            print(f"\n[İŞLENİYOR] Aranıyor ve indiriliyor: {sarki['isim']}")
            try:
                # YouTube'da ara ve ilk sonucu indir
                ydl.download([f"ytsearch1:{sarki['isim']}"])
                sarki['durum'] = 'tamamlandi'
            except Exception as e:
                print(f"Hata: {sarki['isim']} indirilemedi. Detay: {e}")
                sarki['durum'] = 'hata'

            # Her işlemden sonra JSON dosyasını güncelle
            with open(json_file, 'w', encoding='utf-8') as f:
                json.dump(sarkilar, f, ensure_ascii=False, indent=4)


if __name__ == "__main__":
    # Kullanım: python downloader.py
    # İlk önce converter.py çalıştırıp songs.json oluşturduğunuzdan emin olun.
    hedef_klasor = 'mp3_indirmeler'
    mp3_indir_ve_kaydet('songs.json', hedef_klasor)
    print(f"İşlem tamamlandı. MP3 dosyalar '{hedef_klasor}' klasörüne indirilmiştir.")