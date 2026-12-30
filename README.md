# Kaç Yunus vardı?

Yunus imzalı şiirlerin üslubunu ölçen küçük bir deney (stilometri).
Soru: Bu şiirler tek kalemden çıkmış gibi mi, yoksa matematik bir ayrım görüyor mu?

## Kısa cevap

- **Ayrım var.** Hem sitede akademik metni hem Gölpınarlı derlemesinde yeri olan 197 şiir ("çekirdek"), Yunus adıyla dolaşan ama Gölpınarlı'nın (1943 ve Bütün Şiirleri) ya da Tatcı'nın Yunus Emre'ye vermediği 50 şiirden ("dış halka") belirgin biçimde ayrılıyor. Üç mercekte ayırma gücü 0,92, 0,82 ve 0,87 (0,5 yazı tura demek). Şansla açıklanmıyor (p = 0,001).
  Dış halka iki parça: iki kaynakta da akademik metni olmayan 33 şiir ve Âşık Yunus listesinden 17 şiir. Yalnız 33 şiirle bakınca da sonuç aynı: 0,90, 0,79, 0,90.
- **Dış halkanın dili daha genç mi, bilinmiyor.** Elle kurulan listede eskimiş sözcükler çekirdekte 100 kelimede 1,14, dış halkada 0,38. Ama o liste iki gruba bakıldıktan sonra kurulmuştu. Yunus'a bakmadan kurulan 13 listenin 11'inde fark şanstan ayrılmıyor (`11_saat.py`).
- **Şair sayısı çıkmıyor.** Dış halka tek kişi mi, on kişi mi, yoksa ağızdan ağıza değişmiş Yunus şiirleri mi, bu veri söyleyemiyor.
- **Bursalı Âşık Yunus kanıtlanmıyor.** Ona yakıştırılan 17 şiirin 16'sı dış halka tarafına düşüyor, ama ek ve sık kelime düzeyinde dış halkanın geri kalanından ayrılmıyorlar.

- **Yapay zekânın sahte Yunus'u çoğunlukla yakalanıyor.** 60 sahtenin 56'sı. Ama bu genel bir sahte dedektörü değil (aşağıda).
- **Yüzyıl da söylenemiyor.** `7_yuzyil.py` ve `4_dil_saati.png`, `7_yuzyil.png` grafikleri o ilk listeye dayanıyor. "165 yıl daha genç" sonucu geçersiz sayılmalı, videoda kullanılmıyor.

## Çalıştırma

    pip install numpy scipy scikit-learn matplotlib
    bash veri_indir.sh           # metinleri herkese açık depolardan indirir
    python3 1_veri.py            # külliyatı kurar
    python3 2_test.py            # bütün testler, 1-2 dakika
    python3 3_grafik.py          # grafikler/
    python3 5_sahte_yunus.py     # yapay zekânın yazdığı sahteleri sınar
    python3 7_yuzyil.py          # dil hangi yüzyıla yakın
    python3 3_grafik.py          # 5 ve 7'den sonra bir daha: 6. ve 7. grafik de çıkar
    python3 8_sinav.py           # 4. sahnenin verisi
    python3 9_tuzak.py           # 6. sahnenin verisi
    python3 10_kontrol.py        # 7. sahnenin verisi
    python3 11_saat.py           # 8. sahnenin verisi
    python3 12_sahte_sina.py     # 9. sahnenin verisi
    python3 13_etiketsiz.py      # 10. sahnenin verisi
    python3 4_kendi_metnin.py A.txt B.txt   # kendi iki şiir grubunu karşılaştır

Şiir metinleri bu depoda **yok**. Şiirler kamu malı, ama çevriyazılar ve notlar editörlerin olabilir. `kulliyat.json` ve `ham/` klasörünü GitHub'a koyma (`.gitignore` bunu yapıyor).

## Manim kurulumu (videoyu çizmek için)

Testler için gerekmez, yalnız sahneleri çizerken lazım. Sistem Python'u yükselince (örneğin 3.14) eski `manim` komutu kaybolabilir, çünkü Manim eski Python'un klasöründe kalır. Yeniden kurarken `pangocairo >= 1.30.0 is required` hatası çıkarsa eksik olan Python değil, Cairo ve Pango'nun geliştirme paketleridir. Debian ve Ubuntu'da:

    sudo apt install build-essential pkg-config python3-dev libcairo2-dev libpango1.0-dev
    uv venv --python 3.12 .venv
    uv pip install --python .venv manim
    .venv/bin/manim checkhealth

İlk satır yönetici parolası ister, bir kez yeter. Sonrası bu klasörün içinde kalır, sistemdeki Python'a dokunmaz. Paket adları Manim'in kendi kurulum sayfasından. Bu dört satır henüz temiz bir makinede baştan sona denenmedi.

`libcairo2-dev` olmadan da oldu: bu makinede `.venv`, eski Python 3.12 klasöründe kalan Manim 0.19.2 kopyalanıp `cairocffi` ile kuruldu.

### Hazır sahneler

    .venv/bin/python -m manim -qh sahne_01_acilis.py Acilis                 # açılış, 60 sn
    .venv/bin/python -m manim -qh sahne_02_iki_yunus.py IkiYunus            # iki Yunus, 46 sn
    .venv/bin/python -m manim -qh sahne_03_parmak_izi.py ParmakIzi          # parmak izi, 65 sn
    .venv/bin/python -m manim -qh sahne_04_sinav.py Sinav                   # sınav, 37 sn
    .venv/bin/python -m manim -qh sahne_05_yunus.py YunusSiirleri           # Yunus şiirleri, 75 sn
    .venv/bin/python -m manim -qh sahne_06_tuzak.py Tuzak                   # tuzak, 55 sn
    .venv/bin/python -m manim -qh sahne_07_kontrol.py Kontrol               # iki kontrol, 55 sn
    .venv/bin/python -m manim -qh sahne_08_saat.py DilSaati                 # dil saati, 60 sn
    .venv/bin/python -m manim -qh sahne_09_sahte.py SahteYunus              # sahte Yunus, 100 sn
    .venv/bin/python -m manim -qh sahne_10_kac_yunus.py KacYunus            # kaç Yunus, 66 sn

Hızlı önizleme için `-qh` yerine `-ql`. Çıktı `media/` klasörüne gider.

Ortak renkler ve yazı tipleri `tema.py` içinde. Sahne 5 kontrol şiirlerini çizmiyor, çünkü anlatıda onlar 7. sahnede geliyor.

Sahne 5'in sayıları metinleri indirmeden de hazır:

- Noktalar: `sonuc/siir_puanlari.csv`. `cekirdek` camgöbeği, `dis` ve `asik` birlikte dış halka (amber), `kontrol` beyaz. `yalniz_site` satırlarını çizme.
- Gri sahte gruplar: `sonuc/sonuclar.json` içinde `sans_dagilimi.ek` (1000 sayı). Amber çizgi: `test.ek.dis.auc`.
- Renkler ve örnek çizim: `3_grafik.py`.

## Yöntem

1. İmzalar silinir (Yunus, Emre, miskin, âşık, derviş, Taptuk...). Yoksa makine üslubu değil adı okur. Nakarat bir kez sayılır.
2. Üç mercek: harf üçlüleri ve dörtlüleri, kelime sonları (ekler), en sık 150 kelime. Son ikisi konuya en az bağlı olanlar.
3. Her şiir, kendisi çıkarılarak kurulan iki grup merkezine uzaklığıyla puanlanır.
4. Şans sınırı: çekirdeğin içinden, vezni aynı ve boyu yakın 1000 sahte "dış halka" seçilir.

## Doğrulama: şairi bilinen şiirler

Vikikaynak'tan, en az 6 şiiri olan şairlerle:

| Mercek | Tek şiirin şairini bulma (en kalabalık şairi hep tahmin: %6) | İki farklı şairi ayırabilme | Aynı şairde yanlış alarm |
|---|---|---|---|
| Harf dizileri | %43 | %70 | %4 |
| Kelime sonları | %27 | %46 | %3 |
| Sık kelimeler | %21 | %47 | %4 |

Halk ve tekke şairlerinde (19 şair, 155 şiir) harf dizilerinin doğruluğu %28'e iniyor, ötekilerde %55. Yunus ilk grupta. Birbirinin kopyası gibi duran şiirler çıkarılınca toplam yine %43. Şair adları Vikikaynak'ın yazdığı gibi, bazılarında atıf tartışmalı.

Yani yöntem gruplarda iş görüyor, tek bir şiire "bu şunundur" demek için zayıf.
"Ayrım yok" çıkması da "aynı kişi" demek değil: farklı şairlerin üçte biri ile yarısı arası gözden kaçıyor.

## Kontroller

| Soru | Sonuç |
|---|---|
| Fark, şiirlerin meşhur olmasından mı? | Hayır. Çekirdekten, Vikikaynak'ın Yunus Emre sayfasında da bulunan 23 şiir çekirdeğin geri kalanından ayrılmıyor (0,44-0,49), dış halkadan ayrılıyor. |
| Fark, sitenin metni nereden aldığından mı? | Pek değil. Sitede akademik metni olmayan ama Gölpınarlı'da bulunan 14 şiirin 12'si çekirdek tarafında. Çekirdekte çok benzeri olan 4'ü çıkınca 10'da 9 (`10_kontrol.py`, videodaki sayı). Dış halkada böyle ikiz şiir yok. |
| Editör makineyi kandırabilir mi? | **Evet.** Aynı şiirler iki ayrı baskıdan verilince makine onları 0,70-0,93 güçle "ayırıyor". Yalnız iki tarafta da bulunan dizelerle 0,65-0,91, aynı metni iki kez verince 0,50 (`9_tuzak.py`, videodaki sayılar). Bir taraf kitap metni, öteki günümüze aktarım, yani fark yalnız editörden değil, aktarımdan da geliyor. Bu yüzden bütün Yunus şiirleri tek siteden alındı. |
| Makine grupları etiketsiz bulabiliyor mu? | Hayır. Üç ölçü ve birleşimiyle, üç yöntemle 12 deneme, ARI hep 0 ya da altı (`13_etiketsiz.py`). Ayrım ancak grupları biz verince görünüyor. |
| Dil saati işliyor mu? | Tarihi bilinen 40 şairde ölüm yılı ile eskimiş sözcük oranı ters gidiyor (Spearman -0,71). |

## Sahte Yunus testi

`sahte_yunus/` içindeki 60 şiiri **Claude yazdı** (bulutta çalışan bir yapay zekâ, yerel model değil). Hiçbiri Yunus'un değildir, dosyaların başında yazar. 30'u ezberden, 30'u 12 gerçek çekirdek şiiri incelenerek yazıldı. Yazan oturumlara hangi özelliklerin ölçüldüğü söylenmedi. O 12 şiir sınava girmedi.

- **Kopya denetimi:** 870 dizede var olan bir dizeye çok benzeyen yok. 7 dizede dört kelimelik ortak kalıp var ("Yunus der ki ey" gibi).
- **Vezin ve boy:** çekirdekle benzer tutuldu, şans sınırı aynı vezin ve benzer boydaki gerçek şiirlerle kuruldu. Ayırma gücü 0,98 / 0,90 / 0,96, p = 0,001.
- **Sınav:** ezberden yazılanları yalnız örnekle yazılanları görmüş makine değerlendirdi, tersi de öyle.

| Makine gerçeği nereden öğrendi | Yakalanan sahte | Sahte sanılan gerçek, site baskısı | Gölpınarlı baskısı | Vikikaynak (hiç görmediği) |
|---|---|---|---|---|
| Yalnız site baskısı | 57 / 60 | 25 / 185 | **87 / 185** | 9 / 20 |
| Yalnız Gölpınarlı baskısı | 56 / 60 | **80 / 185** | 18 / 185 | 2 / 20 |
| İki baskı birden | **56 / 60** | 31 / 185 | 29 / 185 | 4 / 20 |

İlk iki satır yine editör tuzağı: tek baskı gören makine öteki baskıdaki gerçek şiirlerin neredeyse yarısına sahte diyor. Kullanılacak sonuç üçüncü satır. Eşit sıklıktaki kelimelerin sırası değişince bu sayılar birkaç şiir oynuyor (sahtelerde 55 ile 56 arası gördüm), o yüzden birkaç puanlık farklara anlam yükleme.

**Sızıntısız sınav (`12_sahte_sina.py`, videodaki sayılar).** Yukarıdaki sınavda karar eşiği sınanan sahtelere de bakıyordu, kelime dağarcığı sınanan şiirleri de görüyordu. Düzeltilince: 56 / 60 yakalandı, yanlış alarm site baskısında 14 / 185, Gölpınarlı'da 15 / 185, Vikikaynak'ta 3 / 20, dış halkada 15 / 50. Tek baskıyla öğrenince 19 / 185 ve öteki baskıda 40 / 185. Eşik, gerçeklerin %10'una yanlışlıkla sahte diyecek yere kondu; %5'te 52, %15'te 56 sahte yakalanıyor. Makineye hiç sahte gösterilmezse ayırma gücü 0,58, yani neredeyse yazı tura.

Dış halkadaki gerçek şiirlere de (ilk sınavda 22 / 50, sızıntısızda 15 / 50) sahte diyor. Demek ki ölçtüğü şey "yapay zekâ mı" değil, "çekirdeğe benziyor mu".

Sahteler eskimiş sözcükleri gerçek kadar kullanmış: 100 kelimede 1,24 eskimiş sözcük (aynı gerçek şiirlerde 1,15). Onları ele veren küçük kelimeler: "bir" 1000 kelimede 31 (gerçekte 14), "ise" 0,7 (gerçekte 5,4). Redifler atılınca da "bir" 31'e karşı 14.

### Kendi ekran kartında dene

    ollama pull gemma3:27b
    python3 6_yerel_model.py gemma3:27b
    python3 5_sahte_yunus.py yerel_sahte

Bu betik gerçek bir modelle denenmedi, yalnız Ollama gibi yanıt veren bir deneme sunucusuyla çalıştığı görüldü. Sonuç burada verilen sayılardan farklı çıkabilir.

## Hangi yüzyılın Türkçesi?

Yunus şiirlerinin ortak metni günümüz diline aktarılmış, öteki şairlerinki değil. Bu yüzden sitenin çevriyazı/aktarım çiftlerinden bir sözlük öğrenilip tarihli 40 şaire de uygulandı. Süzgeç tam oturmuyor: ayrılan şiirlerde gerçek aktarımda 1,04 olan oranı 1,39 veriyor.

- **Sınama (her şair, kendisi olmadan):** ortalama hata 114 yıl. Hep ortalama yılı söylesen 160 yıl olurdu. Her beş tahminden dördü ±182 yıl içinde.
- **Çekirdek:** 1510 dolayı (1330-1690). Bilinen tarih 1307, yani saat 200 yıl geç gösteriyor. En eski şairlerde de aynı yöne, ortalama 112 yıl kayıyor.
- **Dış halka:** 1680 dolayı (1490-1860). Bir yüzyıl adı vermeye yetmez.
- **Aradaki fark:** ilk listeyle yaklaşık 165 yıl çıkıyordu. Bağımsız listeler bunu doğrulamadı, kullanma.

## Sınırlar

- Editörler çekirdeği seçerken yazmaların yanında dile ve üsluba da bakmış olabilir. O zaman makine biraz da onların ölçütünü geri okuyor.
- Dış halkanın metinleri yüzyıllarca söylenerek gelmiş olabilir. Genç dil, genç şair demek değildir.
- Gölpınarlı metni taranmış ve hatalı. Kitabı artık belli: *Yunus Emre: Hayatı ve Bütün Şiirleri* (önsözü 18.1.1971). Dosyadaki 282 bölümün hepsi o kitapta, aynı sırada.
- turkbitig.com kaynağını da, günümüze aktaranı da yazmıyor. Hepsinin aynı elden çıktığını bilmiyoruz. Çekirdekten bir şiirin ayrı aktarımı yok, sitedeki tek metni kullanıldı. Çevriyazılı şiirler Tatcı neşrinin yazımına benziyor, doğrulanmadı.
- Âşık Yunus listesi Vikikaynak'taki kişi sayfasından. Kaynak göstermiyor, uzmanların listeleri de birbirini tutmuyor.
- Eskimiş sözcük sepeti, iki grubun kelime sıklıklarına bir kez bakıldıktan sonra kuruldu. Hiçbir sözcük tek başına sonucu taşımıyor: hangisi çıkarılırsa çıkarılsın fark en az 2,4 kat.

## Gölpınarlı 1948'de ne demişti?

Abdülbaki Gölpınarlı, *Yunus Emre Divanı*, cilt 2-3 (Ahmet Halit Kitabevi, İstanbul, 1948). Kitabın şiir bölümü "diğer Yunusların şiirleri"ne ayrılmış. Internet Archive'daki taramadan bakıldı, üç şiirin sayfası görüntüden de doğrulandı:

| Şiir | Numara | Sayfa |
|---|---|---|
| Şol cennetin ırmakları | CII | 477-478 |
| Sordum sarı çiçeğe | CCIV | 541-542 |
| Arayı arayı bulsam izini | CCXXXVI | 565 |

- Dış halkadaki 50 şiirin 38'i bu ciltte (taranmış metinde makineyle eşleştirildi, kaçan olabilir). Çekirdekten "Bu Yokluk Yoluna" da orada, ama Gölpınarlı sonraki kitabında onu Yunus Emre'ye vermiş.
- Bu **bağımsız bir doğrulama değil**: dış halka zaten "Gölpınarlı derlemesinde bulunamayan" şiirler diye kurulmuştu. Yeni olan, onun bu şiirleri yalnız dışarıda bırakmakla kalmayıp başka Yunuslara vermiş olması.
- Kaç kişi olduğunu o da söylemiyor, hep "Yunus, yahut Yunuslar" diye yazıyor.

## Grupların baskılarla denetimi (30 Aralık 2026)

- Çekirdek: 197 şiirin 196'sı Gölpınarlı 1943'te, 197'si Tatcı 2008'de de var.
- Dış halka 56'ydı, 6 şiir ayıklandı. "Bir kez gönül yıktın ise" ile "Sabah mezarlığa vardım" (aslı "Sabahın sinleye vardım") derlemede zaten varmış, kontrol grubuna geçti. "Hey benim ömrüm kuşu", "Aşkın gönlüm yağmaladı", "Beni melamet eyledi" ve "Ey bana iyi diyen, adımı sofu koyan" en az bir editöre göre Yunus Emre'nin, hiçbir gruba alınmadı.
- Hatanın sebebi: site bazı şiirleri yarım dizelerle veriyor, dize araması tam dizeyi bulamıyordu.
- Sonuç değişmedi: 56 şiirle 0,90 / 0,82 / 0,86, 50 şiirle 0,92 / 0,82 / 0,87. 

## Asıl kesin deney

Aynı editörün iki kitabı: Mustafa Tatcı, *Yûnus Emre Dîvânı* ile *Âşık Yunus* (H Yayınları, 2008; ilk baskısı *Âşık Yunus ve Diğer Yunusların Şiirleri*, Kültür Bakanlığı, 1991).
Editör sabit kalınca fark artık editörden gelemez. İki kitaptan en az 15'er, mümkünse 50'şer şiir yazıp `4_kendi_metnin.py` ile karşılaştır.

Daha kolay bulunan ikinci yol: Gölpınarlı'nın 1943 cildi (Yunus Emre) ile 1948 cildi (diğer Yunuslar). Editör yine aynı. Yalnız 1948 önsözünde ikinci grubu bugünkü dille yazdığını söylüyor, yani imla farkı sonucu şişirebilir.

## Daha önce yapılanlar

- A. M. Coşar, "Yunus Emre Divanı'na Metin Madenciliği Yöntemi ile Yaklaşım" (2018): Tatcı neşrinde kelime sıklığı. Bu verinin yazarı bilinmeyen eserlerde kullanılabileceğini öneriyor.
- Coşar ve Berber (2021): benzer sıklık çalışması. Yazar testi yapmıyor.
- Yunus ile Âşık Yunus'u stilometriyle sınayan bir yayın aramalarımda çıkmadı. Bu, olmadığını kanıtlamaz.

## Kaynaklar

- Metinler: github.com/bitig/turkbitig, github.com/abdullatifkaban/Yunus_Emre_Siir, github.com/dikeckaan/kindle-apps (Türkçe Vikikaynak'tan, CC BY-SA 4.0)
- TDV İslâm Ansiklopedisi, "Yûnus Emre": https://islamansiklopedisi.org.tr/yunus-emre
- TEİS, "Yunus Emre": https://teis.yesevi.edu.tr/madde-detay/yunus-emre-yunus-kul-yunus-asik
