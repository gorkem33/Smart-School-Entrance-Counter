🎓 Smart School Entrance Counter

Yapay Zekâ Destekli İnsan Tespiti, Takibi ve Giriş-Çıkış Sayma Sistemi

Smart School Entrance Counter, kamera görüntülerindeki insanların hareketlerini analiz ederek belirlenen sanal bir çizgiden geçen kişileri otomatik olarak saymayı amaçlayan açık kaynaklı bir bilgisayarlı görü projesidir.

Sistem; YOLO nesne tespiti, ByteTrack çoklu nesne takibi ve OpenCV görüntü işleme teknolojilerini bir araya getirerek insanların hareketlerini takip eder ve giriş-çıkış sayılarını hesaplar.

Projenin uzun vadeli hedefi, okul girişlerinde kullanılabilecek, düşük maliyetli, otomatik ve kişisel verilerin korunmasını gözeten bir insan sayma sistemi geliştirmektir.

⸻

🎯 Projenin Amaçları

* Video görüntülerindeki insanları yapay zekâ ile tespit etmek.
* Tespit edilen kişileri video kareleri boyunca takip etmek.
* Sanal bir çizgiden geçen insanları otomatik olarak saymak.
* Giriş (IN) ve çıkış (OUT) hareketlerini birbirinden ayırmak.
* İnsanların takip numaralarını ve sayım sonuçlarını görüntülemek.
* İşlenmiş videoyu yeni bir MP4 dosyası olarak kaydetmek.
* Sistemi farklı yaya hareketi veri setleri üzerinde test etmek.
* Geliştirilen prototipi gerçek okul girişlerinde kullanılabilecek hâle getirmek.

⸻

⚙️ Sistem Nasıl Çalışır?

Sistem beş temel aşamadan oluşmaktadır.

1. Video Girişi

OpenCV kullanılarak önceden kaydedilmiş bir video dosyası okunur.

2. İnsan Tespiti

YOLO modeli, videonun her karesindeki insanları tespit eder.

Tespit edilen kişilerin çevresine sınırlayıcı kutular (bounding boxes) çizilir.

3. İnsan Takibi

ByteTrack algoritması, tespit edilen kişilere geçici takip numaraları (Tracking ID) atar.

Bu numaralar sayesinde aynı kişi ardışık video karelerinde takip edilebilir.

4. Sanal Çizgi Geçişi

Video üzerine yatay bir sanal çizgi yerleştirilir.

Bir kişinin takip noktası bu çizgiyi geçtiğinde hareket yönü belirlenir.

Mevcut sistemde:

* Yukarıdan aşağıya geçiş: IN (Giriş)
* Aşağıdan yukarıya geçiş: OUT (Çıkış)

Kameranın konumuna göre bu yönlerin değiştirilmesi gerekebilir.

5. Sayım ve Görselleştirme

Sistem giriş ve çıkış sayılarını günceller.

İşlenen video üzerinde şu bilgiler gösterilir:

* İnsanların etrafındaki tespit kutuları
* Geçici takip numaraları
* Sanal sayım çizgisi
* Giriş sayısı (IN)
* Çıkış sayısı (OUT)
* Net geçiş sayısı (NET)

Örnek Program Çıktısı

=============================================
SMART SCHOOL ENTRANCE COUNTER
=============================================
People Entered : 125
People Exited  : 18
Net Count      : 107
Output Video   : output.mp4
=============================================

Yukarıdaki sayılar örnek olarak verilmiştir.

Net sayı şu şekilde hesaplanır:

NET = Giriş Sayısı − Çıkış Sayısı

Bu değer, başlangıçtaki kişi sayısı bilinmediği ve tüm geçişler doğru kaydedilmediği sürece binanın içindeki gerçek kişi sayısını göstermez.

⸻

🛠️ Kullanılan Teknolojiler

Teknoloji	Kullanım Amacı
Python	Ana programlama dili
YOLO11	Yapay zekâ ile insan tespiti
ByteTrack	Çoklu insan takibi
OpenCV	Video işleme ve görselleştirme
NumPy	Sayısal işlemler
GitHub	Sürüm kontrolü ve kaynak kod yönetimi
GitHub Codespaces	Bulut tabanlı geliştirme ortamı

İnsan tespiti için varsayılan olarak yolo11n.pt modeli kullanılmaktadır.

⸻

📁 Proje Dosya Yapısı

Smart-School-Entrance-Counter/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── MOT17/
│   └── test/
│       └── MOT17-14-SDP/
│           ├── img1/
│           └── seqinfo.ini
│
├── test.mp4
├── output.mp4
└── yolo11n.pt

Not: MOT17 veri seti, test videoları ve YOLO model dosyaları .gitignore aracılığıyla GitHub’a yüklenmekten hariç tutulmaktadır.

⸻

🚀 Kurulum

1. Projeyi Bilgisayara İndirme

git clone <GITHUB_REPOSITORY_ADRESI>
cd Smart-School-Entrance-Counter

Alternatif olarak proje doğrudan GitHub Codespaces üzerinden açılabilir.

2. Sanal Ortam Oluşturma

python -m venv .venv

Linux veya Codespaces ortamında sanal ortamı etkinleştirme:

source .venv/bin/activate

3. Gerekli Kütüphaneleri Yükleme

python -m pip install -r requirements.txt

requirements.txt dosyası:

ultralytics
opencv-python-headless
numpy

GitHub Codespaces ortamında grafik arayüzü bulunmadığı için OpenCV’nin headless sürümü kullanılmaktadır.

⸻

▶️ Programın Kullanımı

Test Videosuyla Çalıştırma

Proje klasörüne test.mp4 adlı bir video dosyası eklenir.

Ardından terminalde:

python main.py --source test.mp4

komutu çalıştırılır.

Program videodaki insanları tespit eder, takip eder ve çizgiyi geçenleri sayar.

İşlem tamamlandığında:

output.mp4

adlı yeni bir video dosyası oluşturulur.

Bu videoda tespit edilen kişiler, takip numaraları, sayım çizgisi ve giriş-çıkış istatistikleri görüntülenebilir.

Sayım Çizgisinin Konumunu Değiştirme

Varsayılan olarak sayım çizgisi video yüksekliğinin %50’sinde bulunur.

Çizgiyi yukarı taşımak için:

python main.py --source test.mp4 --line-position 0.3

Çizgiyi aşağı taşımak için:

python main.py --source test.mp4 --line-position 0.7

İnsan Tespit Hassasiyetini Değiştirme

python main.py --source test.mp4 --confidence 0.5

Çıktı Dosyasının Adını Değiştirme

python main.py --source test.mp4 --output sonuc.mp4

⸻

📊 MOT17 Veri Seti ile Test

Projenin ilk testlerinde MOT17 (Multi-Object Tracking) veri setinden yararlanılmaktadır.

MOT17, farklı ortamlarda hareket eden yayaların tespit edilmesi ve takip edilmesi için hazırlanmış bir veri setidir.

Resmî veri seti:

https://motchallenge.net/data/MOT17/

Kullanılan Örnek Veri

MOT17/
└── test/
    └── MOT17-14-SDP/
        ├── img1/
        │   ├── 000001.jpg
        │   ├── 000002.jpg
        │   └── ...
        └── seqinfo.ini

MOT17 veri setindeki görüntüler sıralı JPG dosyaları şeklinde bulunmaktadır.

Bu görüntüler OpenCV kullanılarak MP4 formatına dönüştürülür.

Oluşturulan video mevcut insan sayma sisteminde kullanılır.

Test Komutu

python main.py --source test.mp4 --line-position 0.5

Test sonucunda output.mp4 dosyası oluşturulur.

Önemli: MOT17 veri seti esas olarak çoklu nesne takibini değerlendirmek amacıyla hazırlanmıştır. Bu nedenle MOT17 üzerindeki başarılı insan takibi, okul girişlerinde doğru sayım yapılacağını tek başına kanıtlamaz.

⸻

📈 Mevcut Özellikler

Özellik	Durum
YOLO ile insan tespiti	✅ Kodlandı
ByteTrack ile insan takibi	✅ Kodlandı
Sanal sayım çizgisi	✅ Kodlandı
Giriş ve çıkış sayımı	✅ Kodlandı
Çizgi konumunu değiştirme	✅ Kodlandı
Tespit güven eşiğini ayarlama	✅ Kodlandı
İşlenmiş videoyu kaydetme	✅ Kodlandı
MOT17 veri setiyle test altyapısı	✅ Hazır
Canlı kamera desteği	🔄 Planlanıyor
Etkileşimli sayım çizgisi	🔄 Planlanıyor
CSV veri kaydı	🔄 Planlanıyor
Web tabanlı kontrol paneli	🔄 Planlanıyor
Okul girişinde gerçek ortam testi	🔄 Planlanıyor

Not: Kodlanan özelliklerin sayım doğruluğu henüz sistematik testlerle doğrulanmamıştır.

⸻

⚠️ Sistemin Mevcut Sınırlılıkları

1. Takip Numaralarının Değişmesi

Bir kişi görüntüden geçici olarak kaybolduğunda ByteTrack tarafından yeni bir takip numarası atanabilir.

Bu durum aynı kişinin tekrar sayılmasına neden olabilir.

2. Tekrarlanan Geçişler

Mevcut sistem, her takip numarasını aynı yönde en fazla bir kez saymaktadır.

Bu yaklaşım bazı hatalı tekrarları engellerken aynı kişinin daha sonra gerçekleştirdiği gerçek bir geçişin sayılmamasına neden olabilir.

3. Kalabalık Ortamlar

İnsanların birbirlerinin önünden geçmesi veya görüntüde üst üste gelmesi tespit ve takip doğruluğunu azaltabilir.

4. Kamera Açısı

Mevcut sistem yatay bir çizgi kullanmaktadır.

Farklı kamera açıları için çizginin konumunun ve yönünün değiştirilmesi gerekebilir.

5. Giriş ve Çıkış Yönleri

Sistem şu anda yukarıdan aşağıya hareketi giriş olarak kabul etmektedir.

Gerçek okul girişinde kameranın yerleşimine göre bu yönlerin yeniden tanımlanması gerekebilir.

⸻

🔒 Gizlilik ve Kişisel Verilerin Korunması

Proje, kişilerin kimliklerini belirlemeden giriş-çıkış hareketlerini saymayı hedeflemektedir.

Bu kapsamda:

* Yüz tanıma kullanılmamaktadır.
* Öğrencilerin kimlik bilgileri toplanmamaktadır.
* Kişilere geçici takip numaraları verilmektedir.
* Video işleme işlemleri yerel ortamda gerçekleştirilebilir.
* Öğrencilere ait görüntüler herkese açık GitHub depolarına yüklenmemelidir.
* Gerçek okul ortamında uygulama öncesinde gerekli kurumsal izinler ve veri koruma yükümlülükleri değerlendirilmelidir.

Yüz tanıma kullanılmaması, kamera görüntülerinin otomatik olarak kişisel veri kapsamı dışında kaldığı anlamına gelmez.

⸻

🗺️ Proje Geliştirme Aşamaları

Aşama 1 — Video Üzerinden İnsan Sayma

* Python geliştirme ortamının hazırlanması
* YOLO modelinin projeye eklenmesi
* ByteTrack takip algoritmasının kullanılması
* Sanal sayım çizgisinin oluşturulması
* Giriş ve çıkış sayaçlarının geliştirilmesi
* İşlenmiş videonun MP4 formatında kaydedilmesi

Aşama 2 — Test ve Doğruluk Analizi

* Farklı videolar üzerinde testlerin yapılması
* Gerçek geçiş sayılarıyla sistem sonuçlarının karşılaştırılması
* Çizgi çevresindeki hatalı sayımların azaltılması
* Takip numarası değişiminden kaynaklanan hataların giderilmesi
* Farklı kamera açılarının test edilmesi

Aşama 3 — Canlı Kamera Sistemi

* Canlı kamera bağlantısının geliştirilmesi
* Web tabanlı kullanıcı arayüzünün oluşturulması
* Sayım çizgisinin kullanıcı tarafından belirlenmesi
* Anlık giriş-çıkış istatistiklerinin gösterilmesi
* Sayım sonuçlarının CSV formatında kaydedilmesi

Aşama 4 — Okul Ortamında Uygulama

* Yetkili okul güvenlik kamerasıyla entegrasyon
* Yoğun giriş saatlerinde performans testleri
* Yönetim panelinin geliştirilmesi
* Veri güvenliği ve gizlilik değerlendirmelerinin yapılması
* Sistemin gerçek kullanım için hazırlanması

⸻

🌍 Kullanım Alanları

Proje geliştirilerek aşağıdaki alanlarda kullanılabilir:

* Okul giriş-çıkış yoğunluğunun ölçülmesi
* Yaya hareketlerinin analiz edilmesi
* Bina girişlerinde insan sayımı
* Ziyaretçi trafiğinin izlenmesi
* Bilgisayarlı görü eğitimi
* Yapay zekâ ve otomasyon araştırmaları

⸻

📌 Projenin Güncel Durumu

Geliştirme Aşaması: Video Tabanlı Prototip

Projenin ilk sürümünde insan tespiti, çoklu insan takibi ve sanal çizgi üzerinden giriş-çıkış sayımı için gerekli kodlar hazırlanmıştır.

MOT17 veri seti kullanılarak test süreci başlatılmıştır.

Bir sonraki hedef, sayım algoritmasının doğruluğunu artırmak ve canlı kamera desteği geliştirmektir.

⸻

📄 Lisans

Proje için henüz bir açık kaynak lisansı belirlenmemiştir.

⸻

Smart School Entrance Counter

Bilgisayarlı Görü | Yapay Zekâ | Nesne Takibi | Eğitim Teknolojileri

Eğitim ortamları için uygulanabilir ve erişilebilir yapay zekâ çözümleri geliştirmek.
