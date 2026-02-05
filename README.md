# Python Web Scraping

Bu proje, Python ile günlük futbol maçlarını ve bu maçlara dair tahmin verilerini internet üzerinden getiren bir terminal uygulamasıdır.

## Hakkında

Uygulama, web scraping yöntemleri kullanılarak geliştirildi. Belirtilen web sitesindeki veriler analiz edilerek kullanıcıya terminal üzerinden sunuldu. Proje kapsamında aşağıdaki işlemler gerçekleştirildi:

- Web sitesindeki maç kartları incelendi ve gerekli HTML etiketleri tespit edildi.
- Maç bilgileri ve tahmin detayları için özelleştirilmiş fonksiyonlar yazıldı.
- Kullanıcı etkileşimli bir terminal arayüzü oluşturuldu.

## Gereksinimler

Uygulamanın çalışması için aşağıdaki kütüphanelerin yüklü olması gerekir:

- Python 3.x
- requests
- beautifulsoup4

Kütüphaneler aşağıdaki komutla yüklenmelidir:

```bash
pip install requests beautifulsoup4
```

## Kullanım

Uygulamayı başlatmak için terminale aşağıdaki komut girilmelidir:

```bash
python app.py
```

Uygulama çalıştıktan sonra listelenen maçlardan birinin numarası girilmelidir. Tahmin detayları gösterildikten sonra yeni bir sorgu yapılabilir veya 'q' tuşuna basılarak çıkış sağlanabilir.
