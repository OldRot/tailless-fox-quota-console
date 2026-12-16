# Fox

> Her tilkide kuyruk yoktur.

Fox, KYK / GSB yurt ağlarında (`GSBWIFI` / `wifi.gsb.gov.tr`) bağlantı, canlı kota takibi ve ağ yönetimini tek panelden yapan masaüstü/android uygulamasıdır. Sistem tepsisinde çalışır; bağlantıyı kurar, kotayı canlı gösterir ve oturum düşünce arka planda yeniler.

## Görseller

![Genel Bakış](docs/screenshots/dashboard.png)

## Özellikler

- **Tek tıkla giriş:** Kayıtlı hesaplarla GSB Wi-Fi oturumu açar; başka cihaz bağlıysa seçtiğiniz politikaya göre sorar, otomatik sonlandırır veya sadece bildirir.
- **Canlı kota ve günlük bütçe:** Genel ve sosyal medya kotasında kalan tutar, kullanılan miktar, kalan süre ve günlük güvenli harcama sınırını gösterir; kota eşiğin altına inince uyarır.
- **Auto-Pilot:** Oturum düştüğünde arka planda yeniden giriş dener. (Ayarlar'dan açılıp kapatılabilir.)
- **Yoğun saat modu:** Akşam yoğunluğunda paralel kapı denemesi ve ViewState yedeğiyle giriş şansını artırır. (Ayarlar'da.)
- **DNS yönetimi:** Özel DNS açma/kapama için hazır profiller, DNS hız testi ve önbellek temizleme. (Değişiklikler yönetici izni gerektirebilir.)
- **Cloudflare WARP:** Durum göstergesi ile açma/kapama; portal girişi için gerektiğinde geçici duraklatma.
- **Yönetici girişi:** Modem & Sinyal Radarı ve Günlük görünümleri yalnızca Ayarlar'daki yönetici girişinden sonra açılır. Bu görünümlerde çevredeki erişim noktaları puanlanır ve canlı sistem günlüğü görüntülenebilir.
- **Şifreli çoklu hesap:** Hesap bilgileri bu cihazda Windows DPAPI ile şifrelenerek saklanır. Eski `config.ini` dosyaları tek tıkla içe aktarılabilir.
- **Açılış animasyonu:** Uygulama, siteyle aynı tilki çizim animasyonuyla açılır.

## Kurulum

### Hazır sürümler

Sürümler bu deponun **Releases** bölümünde yayınlanır:

- **`Fox.apk`** — Android sürümü (R8 ile karıştırılmış, imzalı). Telefona kurarken "bilinmeyen kaynak" uyarısı çıkması normaldir; kurulumu onaylayın.
- **`Fox.exe`** — Masaüstü taşınabilir sürüm (Nuitka ile derlenir, kod imzalıdır).

### Kaynak koddan çalıştırma

```bash
git clone https://github.com/OldRot/fox.git
cd fox
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Masaüstü `.exe` derlemek için:

```powershell
powershell -ExecutionPolicy Bypass -File build_exe.ps1
```

## Gizlilik ve Güvenlik

- T.C. kimlik numaranız ve şifreniz yalnızca kendi bilgisayarınızda **Windows DPAPI** ile şifrelenir (`%APPDATA%\Fox\config.json`).
- Kimlik bilgileri yalnızca `https://wifi.gsb.gov.tr` adresine gönderilir; günlük dosyalarına hiçbir zaman yazılmaz.
- Yönetici şifresi PBKDF2 ile tuzlu özet olarak saklanır ve yalnızca tanımlandığı cihazda geçerlidir.

## Lisans

MIT — ayrıntılar için `LICENSE` dosyasına bakın.
