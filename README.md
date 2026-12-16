# Fox

> Her tilkide kuyruk yoktur. Fox, KYK / GSB yurt ağlarında bağlantı ve kota takibini kolaylaştırmak için geliştirilmiştir.

KYK / GSB yurt ağları (`GSBWIFI` / `wifi.gsb.gov.tr`) için modern masaüstü bağlantı, canlı kota takip ve ağ yönetim aracı.

---

## Görseller

![Genel Bakış](docs/screenshots/dashboard.png)

---

## Ne İşe Yarar?

- **Tek Tıkla Bağlan & Yoğun Saat Modu:** Akşam yoğunluğunda hızlı yeniden deneme, çift kapı yarışı ve ViewState yedeğiyle tarayıcı beklemeden giriş yapar.
- **Canlı Kota & Günlük Bütçe:** Genel ve Sosyal Medya kotanızı, kalan süreyi ve günlük güvenli harcama sınırını gösterir.
- **Başka Cihaz Bağlıysa Seçenek:** Telefonunuz veya başka bir cihaz açıksa tercihlerinize göre **Bana Sor**, **Otomatik At** ya da **Sadece Bildir** modlarıyla yönetir.
- **Modem & Sinyal Radarı (yönetici):** Çevredeki 2.4 GHz / 5 GHz GSB erişim noktalarını sinyal, bağlı kişi sayısı ve kanal yoğunluğuna göre puanlar; en iyisini önerir ve seçmenizi sağlar. Yönetici girişiyle açılır.
- **DNS Yönetimi & Anlık Hız Testi:** Tek tıkla özel DNS aç/kapat, DNS hız ölçümü, önbellek temizleme ve kota dostu indirme/yükleme hız testi.
- **Auto-Pilot & Cloudflare WARP:** 8 saatte bir düşen oturumları arka planda yeniler, isterseniz WARP tünelini yönetir, sistem tepsisinde çalışır.
- **Şifreli Çoklu Hesap:** Birden fazla hesabı Windows DPAPI ile yerel olarak şifreleyip saklar (eski `gsbwifi-bypass` `config.ini` dosyalarını tek tıkla içe aktarır).
- **Yönetici Girişi & 4 Tema:** Modem & Radar ve Günlük görünümleri, Ayarlar'daki yönetici girişinden sonra açılır. Arayüzde 4 farklı görünüm tarzı bulunur.

---

## Kurulum

### 1. Hazır Sürümler
Hazır sürümler bu deponun Releases bölümünde yayınlanır:
- **`Fox-release.apk`** — Android sürümü (R8 ile karıştırılmış, imzalı).
- **`Fox.exe`** — Masaüstü taşınabilir sürüm (Nuitka ile derlenir, `build_exe.ps1`).

### 2. Kaynak Koddan Çalıştırma
```bash
git clone <fox-depo-adresi>
cd fox
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

*.exe olarak derlemek için:*
```powershell
powershell -ExecutionPolicy Bypass -File build_exe.ps1
```

---

## Gizlilik & Güvenlik

- T.C. Kimlik numaranız ve şifreniz yalnızca kendi bilgisayarınızda **Windows DPAPI** ile şifrelenir (`%APPDATA%\Fox\config.json`).
- Kimlik bilgileri yalnızca `https://wifi.gsb.gov.tr` adresine gönderilir; günlük dosyalarına (log) hiçbir zaman yazılmaz.

---

Umarım işinizi görür! Eksik veya fikir varsa Issue açabilirsiniz.
