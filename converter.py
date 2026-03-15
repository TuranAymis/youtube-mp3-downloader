import json
import os

def txt_to_json(input_file, output_file):
    if not os.path.exists(input_file):
        print(f"Hata: '{input_file}' dosyası bulunamadı! Lütfen dosyanın klasörde olduğundan emin ol.")
        return

    sarki_listesi = []
    # playlist.txt dosyasını okuma
    with open(input_file, 'r', encoding='utf-8') as f:
        for satir in f:
            sarki_adi = satir.strip()
            if sarki_adi:  # Boş satırları atla
                sarki_listesi.append({
                    "isim": sarki_adi,
                    "durum": "bekliyor"
                })

    # songs.json dosyasına yazma
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(sarki_listesi, f, ensure_ascii=False, indent=4)
    
    print(f"Başarılı: {len(sarki_listesi)} şarkı '{output_file}' formatında hazırlandı.")

if __name__ == "__main__":
    # Girdi ve Çıktı dosyaları
    txt_to_json('playlist.txt', 'songs.json')