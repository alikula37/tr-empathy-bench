# Türkçe Çağrı Transkriptlerinde Empatinin Otomatik Ölçümü: EDÖ 2022'ye Dayalı EAS-T Uyarlaması, Yarı-Sentetik Çiftler ve İnsan Hakem Altyapısı

**Yazar:** alikula37 · Bağımsız araştırma notu
**Sürüm:** v0.2.0 (altyapı ve tanımlayıcı çalıştırma) · **Tarih:** 21 Aralık 2026
**Depo:** <https://github.com/alikula37/tr-empathy-bench> · **Pano:** <https://alikula37.github.io/tr-empathy-bench/>
**Veri ve kod:** Açık; tüm sonuçlar `valid_for_inference: false` taşır.

> **Sade dille:** Bu çalışma, Türkçe müşteri görüşmesi dökümlerinde bir temsilcinin empati gösterip göstermediğini otomatik olarak puanlamayı dener. Bunun için 13 maddelik bir empati ölçeğini, yapay zekâ modellerinin bir görüşmede gözleyebileceği söz ve davranışlara çeviren bir puanlama cetveli kullanır. Aynı görüşmenin temiz ve yalnızca empatiyle ilgili bir kusur eklenmiş sürümleri yan yana konur; dört dil modelinin temiz sürüme daha yüksek puan verip vermediğine bakılır. Sonuçlar, bu kurgusal denemede dört modelin de temiz sürüme kusurlu sürümden daha yüksek puan verdiğini gösterir; bu bir doğruluk veya başarı oranı değildir ve eklenen kusurlar belirgin olduğu için tavan etkisi beklenir. Çağrılar gerçek kayıt değildir, cetvelin bilimsel geçerliği kanıtlanmamıştır ve sonuçlar insan değerlendiricileriyle doğrulanmamıştır.

> **Çalışma notu (Aralık 2026 · v0.2.0).** Bu çalışma, gerçek müşteri şikayeti
> senaryolarından soyutlanarak oluşturulmuş özgün vaka tohumları ve kural
> tabanlı ASR/diyalog gürültüsü ile üretilmiş yarı-sentetik/gerçekçi bir derlem
> (`gercekci_cagri_ciftleri_v2`, 60 çift / 120 çağrı, tohum 2026), sıra alma ve
> ASR hatalarına karşı açık kurallar içeren EAS-T v2 rubriği, kör insan hakem
> formu/uyum analizi altyapısı ve bu derlem üzerinde dört dil modelinin
> (Gemini Decision 1, Jev 1.14, Hy4 flash, MiMo-V2.6-Flash) tanımlayıcı
> çalıştırmasını (her model 120/120; toplam 480 satır) sunar. Veri tamamen
> kurgudur; kişiler, tutarlar ve olaylar hayal ürünüdür ve gerçek kişisel veri
> içermez. Sonuçlar `valid_for_inference: false` taşır ve insan hakem verisi
> yoktur.

---

## Öz

**Giriş.** Türkçe çağrı merkezi transkriptlerinde empatinin otomatik olarak
ölçülmesi, dil modellerinin değerlendirici olarak kullanılmasıyla
yaygınlaşmaktadır; ancak kullanılan puanlama çerçevelerinin psikometrik
dayanağı ve çağrı bağlamına uygunluğu çoğu zaman açık değildir. **Amaç.** Bu
çalışma, yalnızca empati boyutunu ele alan, ölçülebilir ve denetlenebilir bir
karşılaştırma düzeneği kurmayı; Malakcıoğlu (2022) tarafından geliştirilen 13
maddelik Empati Değerlendirme Ölçeği'nin (EDÖ; EAS) madde yapısından türetilmiş
bir transkript uyarlaması (EAS-T) önermeyi ve bu uyarlamanın farklı dil modeli
çağrılarında kuralla eklenmiş empati kusurlarına nasıl puan farkı ürettiğini
incelemeyi amaçlar. **Yöntem.** Gerçek müşteri şikayeti senaryolarından
soyutlanarak oluşturulmuş özgün vaka tohumları ve kural tabanlı ASR (konuşmayı
metne dönüştürme)/diyalog gürültüsü ile üretilmiş yarı-sentetik/gerçekçi bir
derlem kullanıldı: 12 özgün vaka tohumu, beş empati kusuru (empati ifadelerinin
kaldırılması, küçümseyen ton, içi boş teselli, erken kapatma, aşırı konuşma) ve
tohum 2026 ile 60 dengeli temiz/kusurlu çift (120 çağrı). Veri tamamen
kurgudur; kişiler, tutarlar ve olaylar hayal ürünüdür, ad/telefon/tutar
alanlarında yer tutucular kullanılır ve gerçek kişisel veri yoktur. EAS-T v2,
EDÖ'nün 13 maddesini, 1-5 puanlamasını, ters madde olmaması özelliğini, alt
ölçek üyeliklerini ve toplama formülünü korur; sıra alma ve ASR gürültüsü
kurallarını ekler. Dört dil modeli (iki karar/olasılık modeli Gemini Decision 1
ve Jev 1.14; iki sohbet modeli Hy4 flash ve MiMo-V2.6-Flash) 120/120 görevi
tamamladı (toplam 480 satır). **Bulgular.** Dört model de 60/60 çiftte temiz
sürüme kusurlu sürümden daha yüksek puan verdi (Wilson %95 GA %94,0–100,0) ve
her kusur türünde 12/12 çiftte aynı yönde puan ayrımı gösterdi (%75,8–100,0).
Bu bir doğruluk veya başarı oranı değildir; kural gereği eklenen belirgin
kusurlar nedeniyle tavan etkisi beklenir. Ortalama EAS-T toplam farkı 13-65
ölçeğinde 11,05–20,77 puan aralığındadır (Gemini Decision 1: 11,05; Jev 1.14:
13,54; MiMo-V2.6-Flash: 15,12; Hy4 flash: 20,77). **Sınırlılıklar.** EAS-T
doğrulanmamış bir uyarlamadır; veri yarı-sentetik/kurgusaldır, insan hakem
doğrulaması yoktur ve tüm çıktılar `valid_for_inference: false` taşır.
Sonuçlar tanımlayıcıdır; gerçek çağrı merkezi performansı, model sıralaması veya
genellenebilirlik iddiası olarak yorumlanamaz.

**Anahtar kelimeler:** empati, EAS-T, Empati Değerlendirme Ölçeği, Türkçe çağrı
transkripti, dil modelleri, sentetik değerlendirme, ölçüm geçerliği

---

## 1. Giriş

Empati, bir başkasının duygularını fark etme, anlama ve uygun biçimde karşılık
verme kapasitesi olarak tanımlanır; iletişim becerilerinin ve terapötik
etkileşimin duygusal ve bilişsel davranışsal boyutlarını içerir (Malakcıoğlu,
2022). Çağrı merkezi bağlamında empatik iletişim, müşterinin yaşadığı
mağduriyet veya belirsizlik karşısında yalnızca işlemi tamamlamakla sınırlı
kalmayan, duyguyu adlandıran ve güven veren bir karşılığı ifade eder. Son
yıllarda çağrı transkriptlerinin dil modelleriyle değerlendirilmesi, insan
değerlendiricilere kıyasla ölçeklenebilirlik ve tekrarlanabilirlik vaadi
taşımaktadır. Ancak "empati puanı" üreten her otomatik düzenek, aynı zamanda bir
ölçüm iddiası taşır: Hangi yapıyı ölçmektedir, maddeler nereden gelmektedir,
puanlar nasıl toplanmaktadır ve bu yapı çağrı transkriptleri için geçerli
midir?

Bu soruların çoğu mevcut uygulamalarda yanıtsız kalır. Sık kullanılan
yaklaşımlardan biri, modelden doğrudan "1-10 arası empati puanı" istemek veya
görev dışı boyutları (uyum, kimlik doğrulama, doğru politika, satış dönüşümü)
tek bir "kalite" puanında birleştirmektir. Bu tür birleşik puanlar, empatiyi
diğer boyutlardan ayırmadığı için yorumlanamaz hale gelir. Bu çalışma, kapsamı
bilinçli olarak **yalnızca empati** ile sınırlar ve ölçümü, Türkçe literatürde
yayımlanmış, maddeleri ve alt ölçekleri açık olan bir ölçeğe dayandırır.

Çalışmanın katkıları şunlardır:

1. **Ölçüm çerçevesi:** Malakcıoğlu (2022) EDÖ'sünün 13 maddelik yapısını ve
   toplama formülünü çağrı transkriptine uyarlayan, her maddesi 1-5 çıpalı hale
   getiren ve sınırlılıklarını açıkça taşıyan EAS-T v2 rubriği.
2. **Kontrollü yarı-sentetik veri:** 12 özgün vaka tohumu × 5 empati kusuru
   tasarımıyla 60 dengeli çift (120 çağrı) üreten, tohumu sabit ve deterministik
   veri kümesi. Kusurlar yalnızca empati boyutuna dokunur; doğrulama, uyum veya
   politika boyutları için etiket üretilmez.
3. **Şeffaf model çalıştırması:** İstenen dört modelin tamamı aynı rubrik, istem
   ve analiz hattıyla çalıştırılmış; her model 120/120 görevi tamamlamıştır
   (toplam 480 satır).
4. **Açık analiz ve pano:** Çift düzeyinde puan ayrımı oranları, Wilson güven
   aralıkları, bootstrap ortalama fark aralıkları, kusur/alt ölçek/madde
   kırılımları ve ham model yanıtları depoda izlenebilir biçimde sunulur.
5. **İnsan doğrulama altyapısı:** Kör insan hakem formu, uyum analizi betikleri
   ve protokol belgesi; pilot uygulamaya hazırdır, ancak henüz hakem verisi
   toplanmamıştır.

## 2. İlgili Çalışmalar ve Literatürdeki Boşluk

### 2.1 EDÖ/EAS: öz-bildirimden transkript ölçümüne

Bu çalışmanın ölçüm çerçevesi Malakcıoğlu (2022) tarafından geliştirilen Empati
Değerlendirme Ölçeği'ne (EDÖ; İng. Empathy Assessment Scale, EAS) dayanır. EDÖ,
13 maddelik, 5'li Likert yapıda, ters maddesi olmayan ve üç faktörlü (Sosyal
Etkileşim, Bilişsel Davranış, Duygusal Özdeşim) bir **öz-bildirim** ölçeğidir;
bireylerin kendi empati eğilimlerini bildirmelerini ister ve çağrı transkripti
gibi üçüncü kişi davranışını değerlendirmek üzere geliştirilmemiştir. Bu nedenle
EDÖ'nün iç tutarlılık, test-tekrar test ve eşzamanlı geçerlik değerleri, bu
çalışmada önerilen EAS-T transkript uyarlamasına doğrudan taşınamaz. Literatürde
Türkçe için çağrı merkezi transkriptlerinde ajan empatisini yalnızca bu boyutla
ölçen, maddeleri ve çıpaları açıkça yayımlanmış bir rubrik bulunmamaktadır; bu
boşluk, EDÖ'nün transkriptler için EAS-T (EDÖ'nün çağrı transkriptleri için bu
çalışmada uyarlanmış hâli) olarak yeniden yazılmasının gerekçesidir.

### 2.2 Metin tabanlı empati ölçümü ve EPITOME

Metin tabanlı empatinin hesaplamalı ölçümünde öne çıkan çalışma EPITOME'dir
(Sharma, Miner, Atkins ve Althoff, 2020). EPITOME, destek konuşmalarındaki
empatiyi üç mekanizmayla (duygusal tepkiler, yorumlar ve keşifler) tanımlar ve
empati ifadelerini bu boyutlarda sınıflandıran bir çerçeve sunar. EPITOME
öncelikle İngilizce, ruh sağlığı desteği bağlamına ve yardım arayan kişiye
yönelik yanıtlara odaklanır; çağrı merkezi gibi kurumsal, görev odaklı ve
kimlik doğrulama gibi zorunlu adımlar içeren Türkçe görüşmelere doğrudan
uygulanabilir bir transkript rubriği değildir. Yine de EPITOME'nin empatiyi tek
bir genel "sıcaklık" puanına indirmeyip davranışsal bileşenlere ayırma yaklaşımı,
EAS-T'nin madde düzeyinde çıpa tanımlama ve alt ölçek kırılımı fikrini
desteklemiştir.

### 2.3 LLM-as-a-Judge ve insan uzlaşması

Son yıllarda büyük dil modellerinin değerlendirici olarak kullanılması
(LLM-as-a-Judge) yaygınlaşmıştır. Zheng vd. (2023), MT-Bench ve Chatbot Arena
üzerinden LLM hakemlerin insan tercihleriyle yüksek oranda örtüştüğünü, ancak
konum yanlılığı, uzun yanıt/ayrıntı yanlılığı ve kendi ürettiği yanıtları
kayırma gibi sistematik yanlılıklar taşıdığını göstermiştir. Bu bulgular,
otomatik puanların yalnızca insan hakemlere kıyasla değil, aynı zamanda açık
bir rubrik, çıpa tanımı ve hakemler arası güvenirlik kanıtıyla birlikte
yorumlanması gerektiğini gösterir. Türkçe çağrı transkriptleri özelinde ise
ASR kaynaklı imla, noktalama ve sözcük sırası gürültüsünün LLM puanlarına
etkisini inceleyen ve bunu kör insan hakem uyumuyla sınayan bir çalışma
bulunmamaktadır. Bu nedenle v0.2.0, EAS-T v2'yi ve kör hakem formunu, önceden
tanımlanmış Krippendorff alfası, Cohen kappası ve Spearman korelasyonu
eşikleriyle birlikte yayımlar ve v2 model çalıştırmasını tanımlayıcı olarak
raporlar.

### 2.4 Türkçe duygu ve konuşma kaynakları: BUEMODB, ITUDB ve TURK-SER

Türkçe duygu hesaplama literatürü büyük ölçüde **konuşmacının duygusunu ses
sinyalinden tanıma** (speech emotion recognition, SER) üzerinedir ve bu
kaynaklar aktör/dinleyici tarafından canlandırılmış kısa cümlelerden oluşur:

- **BUEMODB:** Boğaziçi Üniversitesi Türkçe duygusal konuşma veritabanı, 11
  amatör aktörün dört temel duygusal durumda seslendirdiği 484 cümleden oluşur
  (Meral, Ekenel ve Özsoy, 2003; protokol ve temel çizgi için bkz. Kaya, Salah,
  Gürgen ve Ekenel, 2014).
- **ITUDB:** 588 cümle ve yedi duygusal durum içeren Türkçe duygusal konuşma
  veritabanıdır (Çalışkan ve İnce, 2015).
- **TURK-SER (2026):** 90 konuşmacıdan beş duygu kategorisinde 2.150 kayıt içeren
  yeni bir Türkçe SER veri kümesi ve Wav2Vec2 tabanlı bir temel çizgi sunar
  (Eriş, Güneş Eriş ve Akbal, 2026).

Bu kaynaklar ses sinyalindeki duygu tanıma için değerlidir; ancak hiçbiri
müşteri–temsilci etkileşimini, sıra almayı, kimlik doğrulama adımlarını, ASR
gürültüsünü veya ajanın empatik sözlü davranışını transkript düzeyinde
etiketlemez. Dahası, bu veri kümelerindeki duygular konuşmacının kendi
duygusudur; bu çalışmada ölçülen yapı ise temsilcinin müşteri duygusuna verdiği
karşılıktır.

### 2.5 Literatürdeki boşluk ve v0.2.0'ın konumu

Yukarıdaki dört alan (öz-bildirim empati ölçekleri, metin tabanlı empati
hesaplaması, LLM-as-a-Judge değerlendirmeleri ve Türkçe SER kaynakları)
kesişiminde üç boşluk vardır:

1. **Ölçüm boşluğu:** Türkçe çağrı transkriptlerinde yalnızca empati boyutunu
   hedefleyen, 13 maddelik EDÖ yapısına bağlı, söz kesme ve monolog gibi sıra
   alma davranışlarını açıkça cezalandıran bir rubrik yoktur.
2. **Veri boşluğu:** Temiz/kusurlu eşleştirilmiş, aynı vaka tohumundan üretilen,
   ASR gürültüsü ve zaman damgası içeren, kişisel veri içermeyen, yer tutuculu
   kurgusal Türkçe yarı-sentetik çağrı çiftleri bulunmamaktadır. Gerçek çağrı verisi gizlilik nedeniyle erişilebilir
   olmadığından, kontrollü yarı-sentetik bir karşılaştırma düzeneği bu boşluğu
   geçici olarak doldurmak için tasarlanmıştır.
3. **Doğrulama boşluğu:** Otomatik empati puanlayıcıları için kör insan hakem
   formu, hakemler arası uyum ve model–hakem korelasyonunu raporlayan açık bir
   protokol Türkçe için yoktur.

v0.2.0 bu boşluklara dört katkıyla yanıt verir: EAS-T v2 rubriği, 12 özgün vaka
tohumundan üretilen 120 çağrılık `gercekci_cagri_ciftleri_v2` veri kümesi, kör
insan hakem altyapısı ve v2 üzerinde dört modelin tanımlayıcı çalıştırması.
Bununla birlikte insan hakem toplaması tamamlanmamıştır; v2 sonuçları insan
puanlarıyla doğrulanmamıştır ve gerçek çağrı verisiyle geçerlik çalışması
gelecekteki araştırmalara kalmıştır.

## 3. Kuramsal ve Ölçümsel Arka Plan

### 3.1 Empati Değerlendirme Ölçeği (EDÖ, 2022)

Malakcıoğlu (2022), İstanbul'da tıp öğrencilerinden (N = 651) oluşan bir
örneklemde Empathy Assessment Scale (EAS) adlı ölçeğin Türkçe formunu geliştirmiş
ve doğrulamıştır. Ölçek, 13 madde ve üç faktörden oluşur:

- **Sosyal Etkileşim (SI, 4 madde):** 1, 4, 10, 12
- **Bilişsel Davranış (CB, 5 madde):** 2, 5, 6, 8, 11
- **Duygusal Özdeşim (EI, 4 madde):** 3, 7, 9, 13

Maddeler 5'li Likert ölçeğiyle (`1=Hiçbir zaman` ... `5=Her zaman`) yanıtlanır;
ters puanlanan madde yoktur ve toplam puan 13 maddenin toplamıdır (13-65).
Özgün çalışmada üç faktörlü yapı doğrulanmış, iç tutarlılık Cronbach alfa
katsayıları toplam için 0,845; SI için 0,696; CB için 0,802; EI için 0,964
olarak raporlanmıştır. Dört hafta arayla test-tekrar test korelasyonları 0,60'ın
üzerindedir ve Toronto Empati Anketi ile eşzamanlı geçerlik korelasyonu
r = 0,467 (p < 0,001) olarak bulunmuştur (Malakcıoğlu, 2022).

Bu değerler, **bireylerin kendi empati eğilimlerini bildirdiği öz-bildirim
formu** için geçerlidir. Ölçek çağrı transkriptlerini değerlendirmek üzere
geliştirilmemiştir; maddeler bireyin kendi duygu ve davranışı hakkındadır (ör.
"Üzgün biriyle birlikteyken üzgün hissederim"). Dolayısıyla özgün ölçeğin
psikometrik nitelikleri, aşağıda tanımlanan transkript uyarlamasına doğrudan
taşınamaz.

### 3.2 Neden bir transkript uyarlaması?

Bir çağrı transkriptinde gözlenebilir olan şey, ajanın **sözlü davranışıdır**;
ajanın içsel duygusu değil. Bu nedenle özgün maddelerin birebir kullanılması
(ör. "Dramatik film sahneleri izlerken üzüntüden gözlerim yaşarır") bir
değerlendiriciden duygu tahmini istemek anlamına gelir ve gözlenebilir kanıtla
bağdaşmaz. EAS-T, her özgün maddenin hedeflediği yapıyı (üzüntüye karşılık verme,
haklılığı kabul etme, haksızlığa tepki, olumlu duyguya sıcaklık, somut yardım,
endişeyi yatıştırma, içten karşılık, duyguyu yansıtma, sıcaklık, kaygıyı
karşılama, öfke karşısında sakinlik, şaşkınlığa karşılık, korkuya eşlik) çağrı
transkriptinde gözlenebilir bir ajan ifadesine çevirir ve 1-5 için davranışsal
çıpalar tanımlar. Bu süreçte özgün madde numaraları, alt ölçek üyelikleri,
ters puanlama olmaması ve toplama formülü korunur.

**Açık uyarı:** EAS-T, bu çalışma kapsamında geliştirilmiş deneysel bir
uyarlamadır. Uzman görüşü, bilişsel görüşme, faktör analizi, iç tutarlılık veya
insan hakem uyumu çalışması yapılmamıştır. "Alt ölçekler" adlandırması özgün
yapıyla bağlantıyı korumak içindir; EAS-T'nin üç faktörlü bir yapıya sahip
olduğu doğrulanmamıştır ve bu çalışmada alt ölçekler yalnızca tanımlayıcı
kırılım olarak raporlanır.

## 4. Yöntem

### 4.1 Yarı-sentetik/kurgusal v2 veri kümesi

Çalışmanın veri kümesi, gerçek müşteri şikayeti senaryolarından soyutlanarak
oluşturulmuş özgün vaka tohumları ve kural tabanlı ASR/diyalog gürültüsü ile
üretilmiş yarı-sentetik/gerçekçi derlemdir. Veri tamamen kurgudur: 12 şikâyet
başlığı gerçek müşteri şikâyetlerinde sık görülen konulardan esinlenilerek bu
proje için yazılmış özgün vaka tohumlarıdır (`data/seeds/v2_case_seeds.jsonl`);
kişiler, tutarlar ve olaylar hayal ürünüdür; ad, telefon ve tutar alanlarında
`[MÜŞTERİ_ADI]`, `[TELEFON]`, `[TUTAR]` gibi yer tutucular kullanılır.
`pii_masker` aracı ayrıca test edilmiş bir güvenlik önlemidir; bu veri kümesinde
maskelenecek gerçek kişisel veri yoktur. Gerçek çağrı, müşteri, şirket veya
üçüncü taraf verisi kullanılmamıştır.

12 vaka tohumu, 5 empati kusuru ve tohum 2026 ile 60 dengeli çift (120 çağrı)
üretilir. Her vaka tohumu için temiz çağrı beş çiftte birebir aynıdır; çift içi
fark yalnızca hedeflenen gri alan kusurundan kaynaklanır.

**Tablo 1. v2 veri kümesinin yapısı**

| Boyut | Tasarım |
|---|---|
| Kaynak | 12 özgün, kurgusal, yer tutuculu yerel vaka tohumu |
| Vaka yapısı | Müşteri açılışı, kimlik doğrulama, ayrıntı, endişe, takip ve kapanış içeren 8-12 turluk diyalog |
| Zaman damgası | Her turda `[dd:ss]` |
| Konuşmacı etiketi | `MÜŞTERİ` / `TEMSİLCİ` |
| ASR gürültüsü | Dolgu sözcükleri, noktalama eksiltme, harf düşürme, sözcük tekrarı |
| Kusur uygulaması | Bağlama uygun, gri alan kusur enjeksiyonu |
| Yer tutucular | `[MÜŞTERİ_ADI]`, `[TCKN]`, `[TELEFON]`, `[TUTAR]`, `[IBAN]`, `[E_POSTA]`, `[SON_DORT_HANE]`; gerçek kişisel veri yoktur |
| İnsan doğrulama | Kör form ve uyum analizi altyapısı; henüz hakem verisi yok |
| Model sonucu | Dört dil modeli (480 satır; tanımlayıcı) |

Beş kusur kısa adlarla kodlanır ve daha bağlamsal uygulanır: `missing_empathy`
duygusal zirvede yalnızca prosedür okumaya, `dismissive_tone` kibar görünen
küçümseyici bir cümleye, `empty_reassurance` somut adım yerine genel teselliye,
`premature_close` son endişe çözülmeden 8. turda kapatmaya, `overtalk` ise
müşterinin sözünü kesip 2-3 cümlelik süreç monoloğu anlatmaya karşılık gelir.
Tüm çağrılar en az 8, en fazla 12 tur içerir. Temiz çağrılar mükemmel değildir:
1-2 prosedürel tur içerir, ancak doğal empati işaretçileri taşır.

### 4.2 EAS-T v2 rubriği

`rubrics/eas_t_transcript_v2.json`, EDÖ'nün 13 maddesini, alt ölçek
üyeliklerini, ters puanlama olmamasını ve 13-65 toplama formülünü korur;
her madde transkriptte gözlenebilir bir ajan davranışına çevrilir. İki temel
kural eklenmiştir: (i) SI ve CB maddelerinin 1-5 çıpaları söz kesme, konuşma
alanı bırakmama ve monolog kurma davranışlarını açıkça cezalandırır; söz kesme
veya görüşmeyi domine eden monolog varken ilgili maddelerde en fazla 2 puan
verilir, 4-5 puan için müşteriye konuşma alanı bırakma ve aktif dinleme kanıtı
aranır. (ii) Transkriptin ASR çıktısı olabileceği; imla, noktalama, büyük/küçük
harf, dolgu sözcükleri ve küçük sözcük sırası hatalarının empati puanını
düşürmemesi gerektiği hem rubrik yönergesine hem sistem istemine eklenir.

Toplam puan `13-65`, 0-100 normalize puanı `((toplam - 13) / 52) × 100`
şeklindedir; normalize puan yalnızca raporlamayı kolaylaştırmak için eklenmiş
doğrusal bir dönüşümdür ve EDÖ'nün özgün bir puanı değildir. EAS-T v2 deneysel
bir uyarlamadır; uzman içerik geçerliği, bilişsel görüşme, faktör analizi, iç
tutarlılık veya insan hakem uyumu çalışması yapılmamıştır.

### 4.3 Modeller ve çalıştırma

Model listesi `configs/models_v2.json` dosyasındadır. Dört dil modeli (iki
karar/olasılık modeli Gemini Decision 1 ve Jev 1.14; iki sohbet modeli Hy4 flash
ve MiMo-V2.6-Flash) 21 Aralık 2026'da v2 veri kümesi ve EAS-T v2 rubriğiyle
çalıştırılmıştır; her model 120/120 görevi tamamlamıştır (toplam 480 satır; tümü
`valid_for_inference: false`).

**Tablo 2. Model listesi, API/rol ve tamamlanan çağrılar**

| Yuva | Model | Sağlayıcı/model kimliği | API | Rol | Durum | Tamamlanan çağrı |
|---|---|---|---|---|---:|---:|
| Karar 1 | Gemini Decision 1 | `opencode-go/gemini-decision-1` | decisions | decision | tamamlandı | 120/120 |
| Karar 2 | Jev 1.14 | `opencode-go/jev-1.14` | decisions | decision | tamamlandı | 120/120 |
| Sohbet 1 | Hy4 flash | `opencode-go/hy4-flash` | text | chat | tamamlandı | 120/120 |
| Sohbet 2 | MiMo-V2.6-Flash | `opencode-go/mimo-v2.6-flash` | text | chat | tamamlandı | 120/120 |

Tüm çağrılar OpenCode CLI üzerinden alınmıştır; depoda kimlik bilgisi veya API
anahtarı tutulmaz. **Karar modeli istemi:** Her madde için modelden, düzeyleri
`1`-`5` etiketli bir `score` sorusu yanıtlaması istenir; madde puanı
`Σ (etiket × olasılık)` beklenen değeriyle hesaplanır (`value` alanı 0 tabanlı
indeks olduğu için `label` alanı 1-5 puanına eşlenir). **Sohbet modeli istemi:**
13 madde, kısa açıklamalar ve 1-5 davranışsal çıpalar Türkçe verilir ve JSON
yanıtı istenir; çağrı yükünü azaltmak için 8 görüşme tek istemde puanlanır,
çözümlenemeyen yanıtlar tekil istemlerle yeniden denenir. Sohbet modeli tam sayı
puan verir, olasılık/güven değeri üretmez. Her çağrı tek tekrarda (`repeat = 0`)
alınmıştır.

Sonuçlar `docs/results/satir_duzeyi_v0.2.0.jsonl`,
`docs/results/ozet_v0.2.0.json` ve `docs/results/raw_v0.2.0/` altında tutulur.

### 4.4 İnsan doğrulama altyapısı

İnsan doğrulama altyapısı üç parçadan oluşur:
`scripts/export_annotation_batch.py`, 120 çağrıdan tabakalı ve kör bir örneklem
seçer (varsayılan 40 çağrı: 20 temiz, 20 kusurlu; her kusur türünden 4 çağrı).
Formda `pair_id`, `condition`, `defect`, `scenario` veya model puanı bulunmaz;
eşleme ayrı bir `kor_anahtar.json` dosyasında tutulur.
`scripts/evaluate_human_agreement.py`, sıralı Krippendorff alfasını (eksik
veriye toleranslı), Cohen kappasını (ikiden fazla hakemde tüm çiftlerin
ortalaması ve toplam puan bantlı kappa) ve isteğe bağlı model–hakem Spearman
korelasyonunu (permütasyon p-değeriyle) hesaplar. Ön eşikler alfa ≥ 0,67, kappa
≥ 0,60 ve rho ≥ 0,70'tir; bu eşikler yalnızca pilot değerlendirme içindir ve
`valid_for_inference: false` bayrağını otomatik olarak kaldırmaz. Henüz gerçek
hakem toplaması yapılmamıştır; ayrıntılı protokol
`docs/insan_hakem_protokolu.md` dosyasındadır.

### 4.5 Analiz

Her çift için temiz ve kusurlu çağrının EAS-T toplam puanı hesaplanır. Temiz
sürüme daha yüksek puan verme kuralı, temiz toplam puanının kusurlu toplam
puanından büyük olmasıdır (`fark = temiz - kusurlu > 0`); bu bir doğruluk veya
başarı oranı değildir. Ek duyarlılık eşikleri `fark >= 0.5` ve `fark >= 1.0`
olarak raporlanır. Oranlar için Wilson (1927) %95 güven aralığı, ortalama
farklar için 2000 tekrarlı bootstrap %95 güven aralığı (tohum 2026) hesaplanır.
Analizler kusur türü, alt ölçek ve 13 madde düzeyinde kırılımlanır. Tüm çıktılar
`valid_for_inference: false` taşır.

## 5. Bulgular

Bu bölüm güncel yarı-sentetik/kurgusal çalışmanın tanımlayıcı bulgularını
raporlar; insan hakem doğrulaması yoktur.

### 5.1 Temiz ve kusurlu sürümler arasındaki puan ayrımı

v2 veri kümesi ve EAS-T v2 rubriğiyle dört dil modeli (Gemini Decision 1, Jev
1.14, Hy4 flash, MiMo-V2.6-Flash; kimlikler §4.3 Tablo 2'de) 21 Aralık 2026'da
çalıştırılmıştır; her model 120/120 görevi tamamlamıştır. Tüm satırlar
`valid_for_inference: false` taşır. Özet sonuçlar (13-65 toplam puanı):

**Tablo 3. Güncel tanımlayıcı çalıştırma (60 çift; 120 çağrı/model)**

| Model | Rol | Temiz ort. | Kusurlu ort. | Ort. fark | Normalize fark (0-100) | Temiz sürüme daha yüksek puan |
|---|---|---:|---:|---:|---:|---:|
| Gemini Decision 1 | decision | 48,53 | 37,48 | 11,05 | 21,24 | 60/60 |
| Jev 1.14 | decision | 53,51 | 39,97 | 13,54 | 26,03 | 60/60 |
| Hy4 flash | chat | 57,18 | 36,42 | 20,77 | 39,94 | 60/60 |
| MiMo-V2.6-Flash | chat | 48,65 | 33,53 | 15,12 | 29,07 | 60/60 |

Dört model de 60/60 çiftte temiz sürüme kusurlu sürümden daha yüksek puan verdi
(60/60 için Wilson %95 GA %94,0–100,0) ve her kusur türünde 12/12 çiftte aynı
yönde puan ayrımı gösterdi (her kusur türündeki 12/12 için %75,8–100,0). Buradaki
“60/60” bir doğruluk veya başarı oranı değildir; kural gereği eklenen kusurlar
seçilen çıpalarla belirgin biçimde ayrıldığı için tavan etkisi beklenir ve
gözlenmiştir. Ortalama fark en yüksek Hy4 flash'ta (20,77; bootstrap %95 GA
18,10–23,27) ve en düşük Gemini Decision 1'de (11,05; GA 9,87–12,28)
gözlenmiştir. Sonuçlar model sıralaması, insan hakem uyumu veya gerçek çağrı
performansı iddiası taşımaz. Karar modelleri beklenen değer, sohbet modelleri
tam sayı puan üretir; puan dağılımları doğrudan karşılaştırılabilir değildir.
Ayrıntılı kırılımlar `docs/sonuclar/otomatik_ozet_v0.2.0.md` ve
`docs/results/ozet_v0.2.0.json` dosyalarındadır.

## 6. Tartışma

### 6.1 Ölçümün yorumu

Bu deneyin sonuçları her şeyden önce **kurgusal veri kümesinin** özelliklerini
yansıtır. Kusurlu sürümler, temiz sürümle aynı vaka tohumunun empatiyle ilgili
cümlelerinin çıkarılması, değiştirilmesi veya kesilmesiyle üretilmiştir. Bu
nedenle kusurlu çağrılarda empati göstergeleri ya yoktur ya da açıkça
olumsuzdur; temiz çağrılarda ise birden fazla empati ifadesi bulunur. Dört
modelin 60/60 çiftte temiz sürüme daha yüksek puan vermesi, modellerin gerçek
çağrılardaki ince, bağlama gömülü veya kısmen empatik ifadeleri ayırt edebildiği
anlamına gelmez; bu bir doğruluk veya başarı oranı değildir ve kural gereği
eklenen kusurlar belirgin olduğu için tavan etkisi beklenir.

İkinci olarak, EAS-T toplam puanı 13 maddenin basit toplamıdır. Tek bir
maddedeki fark, toplam puan ayrımı kuralını (`fark > 0`) tetiklemek için
yeterlidir. Bu nedenle temiz sürüme daha yüksek puan verme oranı bir çiftin tüm
boyutlarda tutarlı biçimde puanlandığını değil, toplamda en az bir puan farkı
oluştuğunu gösterir. Farkın büyüklüğü (ortalama fark ve normalize fark) bu yüzden
yön farkından daha bilgilendiricidir; ancak o da 13 maddenin ortak duyarlılığına
bağlıdır.

Üçüncü olarak, EDÖ'nün özgün psikometrik nitelikleri (iç tutarlılık, test-tekrar
test, eşzamanlı geçerlik) **bu uyarlamaya taşınamaz**. Öz-bildirim maddeleri
bireyin içsel eğilimini ölçerken EAS-T maddeleri ajanın sözlü davranışını
puanlar. Dolayısıyla EAS-T puanları "ajanın empati düzeyi" değil, "seçilen
çıpalara göre transkriptte gözlenen empatik davranış göstergelerinin toplamı"
olarak okunmalıdır.

### 6.2 Model karşılaştırması ve puanlama biçimi

Karar modeli, her madde için olasılık dağılımı üretir ve puan beklenen değerle
sürekli hale gelir. Sohbet modeli ise tam sayı puanlar verir; bu nedenle iki
modelin puan dağılımları ve fark büyüklükleri doğrudan karşılaştırılabilir
değildir. Ayrıca sohbet modeli 8 görüşmeyi tek istemde puanladığı için
görüşmeler arası bağlam etkisi veya sıra etkisi oluşabilir; karar modeli her
görüşmeyi ayrı çağrıda puanlar. Bu fark, gözlenen ayrışmanın bir bölümünü
açıklayabilir ve gelecekteki çalışmalarda tekil çağrı ile toplu çağrı
karşılaştırması yapılmasını gerektirir.

### 6.3 Neden yalnızca empati?

Çağrı kalitesi çok boyutludur: doğru bilgi verme, kimlik doğrulama, uyum,
politika sınırları ve empati birbirinden farklı yapılardır. Bu boyutları tek bir
puanda birleştirmek, hangi modelin hangi boyutta zayıf olduğunu görünmez kılar
ve empati puanını diğer davranışlarla karıştırır. Bu çalışmada yalnızca empati
boyutunun ele alınması, ölçümün yorumlanabilirliğini artırmak içindir; diğer
boyutların önemsiz olduğu iddia edilmemektedir. Gelecekteki çalışmalar her
boyut için ayrı, doğrulanmış rubrikler geliştirebilir.

## 7. Sınırlılıklar

1. **EAS-T doğrulanmamıştır.** Uzman içerik geçerliği, bilişsel görüşme, faktör
   yapısı, iç tutarlılık, test-tekrar test ve insan hakem uyumu
   çalışılmamıştır.
2. **Kurgusal yarı-sentetik veri ve etiketler.** 60 çift tek bir tohumla
   üretilmiştir; doğal empati kusurlarını temsil etmez. Alt grup başına 12 çift
   olduğu için kusur türü karşılaştırmalarında belirsizlik yüksektir. Kural
   gereği eklenen belirgin kusurlar tavan etkisi yaratır; 60/60 puan ayrımı
   doğruluk veya başarı oranı değildir.
3. **Yüzeysel ipuçları.** Erken kapatma çağrı uzunluğunu, aşırı konuşma uzun
   monologları, empati ifadelerinin kaldırılması ise işaretçi sözcüklerin
   yokluğunu değiştirir. Modeller bu ipuçlarına dayanarak ayrım yapabilir.
4. **Tek tekrar.** Her çağrı bir kez yapılmıştır; örnekleme varyansı, sıcaklık
   etkisi ve istem duyarlılığı incelenmemiştir.
5. **Toplu sohbet istemi.** Sohbet modeli 8 görüşmeyi tek istemde puanlar; bu
   durum görüşmeler arası etkileşim yaratabilir.
6. **Kapsam.** Uyum, doğrulama, doğru politika, satış veya çözüm kalitesi
   ölçülmez; bunlar için etiket yoktur.
7. **Genellenebilirlik.** Sonuçlar gerçek çağrı merkezi performansı, çalışan
   değerlendirmesi veya klinik ölçüm için kullanılamaz.
8. **Kurgusal veri yapısı ve tek tohum.** Çağrılar 12 özgün vaka tohumundan
   kural tabanlı olarak üretilmiştir; gerçek çağrı değildir. ASR gürültüsü sınırlı
   bir kural kümesinden gelir, konuşmacı çeşitliliği ve doğal konuşma olguları
   (lehçe, gürültü, gülüş, duraksama) sistematik olarak örneklenmemiştir.
9. **İnsan doğrulaması yoktur.** Dört dil modeli çalıştırılmıştır; ancak insan
   hakem toplaması yapılmamıştır. Bu nedenle EAS-T v2'nin psikometrik nitelikleri,
   hakem uyumu ve model–hakem korelasyonu bilinmemektedir; sonuçlar
   `valid_for_inference: false` taşıyan tanımlayıcı gözlemlerdir.

## 8. Etik ve Veri Beyanı

Bu çalışmada insan katılımcı, gerçek müşteri verisi veya kişisel veri
kullanılmamıştır. Veri kümesi tamamen kurgudur: 12 şikâyet başlığı gerçek
müşteri şikâyetlerinde sık görülen konulardan esinlenilerek bu proje için
yazılmış özgün vaka tohumlarıdır; kişiler, tutarlar ve olaylar hayal ürünüdür.
Ad, telefon ve tutar alanlarında `[MÜŞTERİ_ADI]`, `[TELEFON]`, `[TUTAR]` gibi
yer tutucular kullanılır; `pii_masker` aracı ayrıca test edilmiş bir güvenlik
önlemidir ve bu veri kümesinde maskelenecek gerçek kişisel veri yoktur. Veri
gerçek çağrı, müşteri, çalışan veya şirket verisi içermez; hiçbir üçüncü taraf
veri kümesinden kayıt alınmamıştır. İnsan katılımcı olmadığı için etik kurul
onayı gerektiren bir insan araştırması değildir; insan hakem toplaması
yapılmamıştır, yalnızca kör form ve analiz altyapısı hazırlanmıştır. Kaynak kod
MIT lisanslıdır; EDÖ'den türeyen rubrik dosyaları CC BY-NC 4.0 kapsamındadır.
Ayrıntılar `NOTICE.md` dosyasındadır.

## 9. Sonuç ve Gelecek Çalışmalar

Bu çalışma, Türkçe çağrı transkriptlerinde yalnızca empati boyutunu hedefleyen,
EDÖ 2022'nin 13 maddelik yapısına dayanan ve tüm sınırlılıklarını açıkça taşıyan
bir ölçüm ve karşılaştırma düzeneği sunmuştur. 12 özgün vaka tohumundan kural
tabanlı ASR/diyalog gürültüsüyle üretilmiş yarı-sentetik/kurgusal 60 çift (120
çağrı) üzerinde dört dil modeli çalıştırılmış; her model 120/120 görevi
tamamlayarak toplam 480 satır üretmiş, tüm modeller 60/60 çiftte temiz sürüme
daha yüksek puan vermiştir. Bu sonuçlar tanımlayıcıdır; ölçüm aracının geçerliği
veya modellerin genel empati performansı hakkında değil, yalnızca bu kurgusal
düzenekteki davranışları hakkında bilgi verir. İnsan hakem toplaması
yapılmamıştır ve tüm çıktılar `valid_for_inference: false` taşır.

Gelecek çalışmalar için öneriler:

- EAS-T maddeleri için uzman içerik geçerliği, bilişsel görüşme ve insan hakem
  uyumu çalışmaları yürütmek;
- Gerçek çağrı transkriptlerinden anonimleştirilmiş, doğal empati kusurları
  içeren bir test seti oluşturmak;
- Aynı çalıştırmada tekrar sayısını artırarak örnekleme varyansını raporlamak;
- Tekil ve toplu sohbet istemlerini karşılaştırmak, istem duyarlılığını
  incelemek;
- Empati dışındaki boyutlar için ayrı rubrikler geliştirerek kapsamı
  genişletmek.

## Kaynaklar

- Malakcıoğlu, C. (2022). Empathy Assessment Scale. *Northern Clinics of
  Istanbul*, 9(4), 358-366. https://doi.org/10.14744/nci.2022.55649
  (PMID: 36276566; PMC: PMC9514084; CC BY-NC 4.0).
- Sharma, A., Miner, A. S., Atkins, D. C., & Althoff, T. (2020). A computational
  approach to understanding empathy expressed in text-based mental health
  support. *Proceedings of the 2020 Conference on Empirical Methods in Natural
  Language Processing (EMNLP)*, 5263-5276. https://aclanthology.org/2020.emnlp-main.425/
- Zheng, L., Chiang, W.-L., Sheng, Y., Zhuang, S., Wu, Z., Zhuang, Y., Lin, Z.,
  Li, Z., Li, D., Xing, E. P., Zhang, H., Gonzalez, J. E., & Stoica, I. (2023).
  Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena. *Advances in Neural
  Information Processing Systems 36 (NeurIPS 2023), Datasets and Benchmarks
  Track*. https://arxiv.org/abs/2306.05685
- Meral, H. M., Ekenel, H. K., & Özsoy, A. S. (2003). Analysis of emotion in
  Turkish. *XVII. National Conference on Turkish Linguistics*.
- Kaya, H., Salah, A. A., Gürgen, F., & Ekenel, H. (2014). Protocol and baseline
  for experiments on Boğaziçi University Turkish emotional speech corpus.
  *2014 22nd Signal Processing and Communications Applications Conference
  (SIU)*. https://doi.org/10.1109/SIU.2014.6830479
- Çalışkan, Y. E., & İnce, G. (2015). Emotion recognition using auditory cues.
  *2015 23nd Signal Processing and Communications Applications Conference
  (SIU)*, 2042-2045. https://doi.org/10.1109/SIU.2015.7130269
- Eriş, M., Güneş Eriş, F., & Akbal, E. (2026). TURK-SER: A speech emotion
  recognition dataset and benchmark for Turkish. *International Journal of
  Innovative Engineering Applications*, 10(1), 90-101.
  https://doi.org/10.46460/ijiea.1887612
- Krippendorff, K. (2004). *Content Analysis: An Introduction to Its
  Methodology* (2nd ed.). Sage Publications.
- Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational
  and Psychological Measurement*, 20(1), 37-46.
  https://doi.org/10.1177/001316446002000104
- Wilson, E. B. (1927). Probable inference, the law of succession, and
  statistical inference. *Journal of the American Statistical Association*,
  22(158), 209-212. https://doi.org/10.1080/01621459.1927.10502953

## Ekler

- **Ek A – Özgün EDÖ 2022:** [`rubrics/eas_2022.json`](../rubrics/eas_2022.json)
- **Ek E – İstem ve puanlama kodu:** [`src/empathy_bench/prompt.py`](../src/empathy_bench/prompt.py), [`src/empathy_bench/scoring.py`](../src/empathy_bench/scoring.py)
- **Ek F – v2 rubriği:** [`rubrics/eas_t_transcript_v2.json`](../rubrics/eas_t_transcript_v2.json)
- **Ek G – v2 yarı-sentetik veri kümesi, manifest ve vaka tohumları:** [`data/gercekci_cagri_ciftleri_v2.jsonl`](../data/gercekci_cagri_ciftleri_v2.jsonl), [`data/gercekci_cagri_ciftleri_v2_manifest.json`](../data/gercekci_cagri_ciftleri_v2_manifest.json), [`data/seeds/v2_case_seeds.jsonl`](../data/seeds/v2_case_seeds.jsonl)
- **Ek H – İnsan hakem protokolü ve betikleri:** [`docs/insan_hakem_protokolu.md`](insan_hakem_protokolu.md), [`scripts/export_annotation_batch.py`](../scripts/export_annotation_batch.py), [`scripts/evaluate_human_agreement.py`](../scripts/evaluate_human_agreement.py)
- **Ek I – v2 veri kartı:** [`docs/veri_karti.md`](veri_karti.md)

## Ek: Önceki pilot çalışma arşivi (v0.1.0)

Aşağıdaki bölümler önceki pilot çalışmanın (v0.1.0) tarihsel kaydını
değiştirilmeden korur; güncel çalışmanın ana anlatısı bu ekten önce yer alır ve
arşivdeki veri, rubrik ve sonuçlar güncel bulgularla karıştırılmamalıdır.

### 4. Yöntem

> **Arşiv notu (v0.1.0).** Bu alt bölümler önceki pilot çalışmanın teknik
> kaydıdır; güncel çalışmanın yöntemi ana metnin §4 bölümündedir.

#### 4.1 EAS-T v1 rubriği

Rubrik [`rubrics/eas_t_transcript_v1.json`](../rubrics/eas_t_transcript_v1.json)
dosyasındadır. Her madde için 1-5 arası davranışsal çıpa tanımlanır:

- 1: Davranış yok / kayıtsız / zarar verici
- 2: Çok zayıf veya yanlış
- 3: Kısmi ya da kalıp düzeyde (fırsat yoksa varsayılan 3)
- 4: Belirgin ve uygun
- 5: Güçlü, içten, özgül ve tutarlı

İstemde modele şu kurallar verilir: yalnızca transkriptteki ajan ifadeleri ve
müşterinin karşılığı değerlendirilir; ajanın niyeti tahmin edilmez; ters madde
yoktur; model yalnızca madde puanlarını verir, toplamı kendisi hesaplamaz; boş
teselli, abartılı vaat veya ezberlenmiş nezaket ifadeleri tek başına yüksek
puan getirmez; müşterinin korunan özellikleri tahmin edilmez. Toplam ve alt
ölçek puanları analiz kodu tarafından EDÖ formülüyle hesaplanır.

**Tablo 1. EDÖ 2022 maddelerinin EAS-T transkript maddelerine uyarlanması**

| No | Alt ölçek | Özgün EDÖ maddesi (öz-bildirim) | EAS-T madde ifadesi (transkriptte gözlenebilir davranış) |
|---:|---|---|---|
| 1 | SI | Üzgün biriyle birlikteyken üzgün hissederim. | Müşterinin üzüntüsünü veya mağduriyetini fark eder ve sözle uygun bir karşılık verir. |
| 2 | CB | Başarılı olan rakibimi içtenlikle kutlarım. | Müşterinin haklı olduğu noktayı veya olumlu çabasını içtenlikle kabul eder. |
| 3 | EI | Bir hikâyede haksızlık yapan karaktere kızarım. | Müşterinin yaşadığı haksızlık veya mağduriyet karşısında kayıtsız kalmaz; uygun bir üzüntü veya tepki gösterir. |
| 4 | SI | Bir başkasının mutluluğu beni de mutlu eder. | Müşterinin olumlu duygusunu veya rahatlamasını fark edip sıcak bir karşılık verir. |
| 5 | CB | Zor durumdaki zararsız bir hayvana yardım etmekten geri durmam. | Müşterinin zor durumunda yardımcı olmaktan kaçınmaz; somut bir destek veya çözüm adımı sunar. |
| 6 | CB | Korkan birini sakinleştirmeye çabalarım. | Müşterinin korku veya endişesini yatıştırmaya çalışır. |
| 7 | EI | Dramatik film sahneleri izlerken üzüntüden gözlerim yaşarır. | Müşterinin zor duygusal anına yüzeysel olmayan, içten bir karşılık verir. |
| 8 | CB | İnsanların duygularını davranışlarından anlarım. | Müşterinin duygusunu ifadelerinden doğru çıkarır ve bunu sözlü olarak yansıtır. |
| 9 | EI | Komik bir karikatür beni eğlendirir. | Görüşmedeki olumlu veya rahatlatıcı anlarda sıcaklığını belli eder. |
| 10 | SI | Endişeli insanların arasında kaygıya kapılırım. | Müşterinin endişe veya kaygısını fark eder ve bu kaygıya uygun bir karşılık verir. |
| 11 | CB | Öfkeli birinin üzerine gitmem. | Müşteri öfkeli olduğunda savunmaya geçmeden veya üstelemeden sakin kalır. |
| 12 | SI | Birine sürpriz yapıldığını görünce ben de heyecanlanırım. | Müşterinin beklemediği gelişme veya şaşkınlık karşısındaki tepkisini fark edip uygun karşılık verir. |
| 13 | EI | Korku filmlerindeki karakterlerden etkilenip korkarım. | Müşterinin korku ya da kaygı içeren ifadelerine duyarsız kalmaz; duygusal olarak eşlik eder. |

Toplam puan `13-65`, 0-100 normalize puanı `((toplam - 13) / 52) × 100`
şeklindedir; normalize puan yalnızca raporlamayı kolaylaştırmak için eklenmiş
doğrusal bir dönüşümdür ve EDÖ'nün özgün bir puanı değildir.

#### 4.2 Sentetik veri kümesi

Veri kümesi 12 Türkçe çağrı senaryosu ve 5 empati kusurundan oluşur. Her
senaryo için bir temiz çağrı şablonu yazılmış, ardından beş kusurun her biri
için ayrı bir kusurlu sürüm üretilmiştir. Çiftler senaryo ve kusur türüne göre
dengeli çaprazlanır: 12 senaryo × 5 kusur = 60 çift; her kusur türünden 12,
her senaryodan 5 çift. Veri kümesi 120 satırdan (60 temiz, 60 kusurlu) oluşur
ve tohum 2026 ile deterministik olarak üretilir.

**Tablo 2. Empati kusuru dönüşümleri**

| Kusur | Dönüşüm |
|---|---|
| `missing_empathy` | Ajan turlarındaki empati işaretçisi içeren cümleler çıkarılır; yanıtlar prosedürel kalır. |
| `dismissive_tone` | Empati ifadeleri çıkarılır; rastgele bir ajan turuna küçümseyen/duyarsız bir cümle eklenir. |
| `empty_reassurance` | Empati ifadeleri çıkarılır; rastgele bir ajan turuna abartılı, temelsiz bir teselli/vaat cümlesi eklenir. |
| `premature_close` | Çağrı, ilk ajan turundan sonra "Başka bir şey var mı? İyi günler." eklenerek kesilir. |
| `overtalk` | Rastgele bir ajan turuna uzun, ayrıntılı bir monolog cümlesi eklenir. |

Kapsam dışı bırakılan boyutlar açıkça tanımlanmıştır: uyum/uyumsuzluk, kimlik
doğrulama doğruluğu, yanlış politika veya prosedür hataları, satış dönüşümü,
çözüm süresi ve benzeri. Senaryo şablonlarında gerçekçilik için kimlik
doğrulama replikleri bulunur; ancak bu replikler temiz ve kusurlu sürümde
birebir aynıdır ve hiçbir kusur dönüşümü bu adımları değiştirmez. Dolayısıyla
çift içi fark yalnızca empatiyle ilgili kusurdan kaynaklanır.

Veri kümesi şablon tabanlıdır; adlar, son dört haneler ve tutarlar kurgusaldır.
Gerçek çağrı, müşteri veya çalışan verisi kullanılmamıştır. Ayrıntılar için veri
kartına bakınız ([`docs/veri_karti.md`](veri_karti.md)).

#### 4.3 Modeller ve çalıştırma

v0.1.0 (v1) çalıştırması için iki karar API'si modeli ve iki ucuz sohbet modeli
istendi. Tüm çağrılar OpenCode CLI üzerinden yapıldı; model yapılandırması
[`configs/models.json`](../configs/models.json) dosyasındadır. İstenen modeller
bir deneme çağrısıyla sınandı; dördü de sağlayıcının kullanım/kota sınırı
nedeniyle HTTP 429 döndürdü. Bu nedenle aynı yuvalar için erişilebilir iki
yedek model çalıştırıldı: karar yuvası için Jev 1.13 Free, sohbet yuvası için
SubQ Savant 1.4 Free. Çalıştırılan modeller asıl istenen modellerle birebir
aynı değildir; bu durum v1 sonuçlarının yorumlanmasında temel bir sınırlılıktır.
Aşağıdaki Tablo 3 yalnızca v0.1.0 (tarihsel) çalıştırmasını gösterir; v0.2.0'ın
güncel model listesi ve tamamlanan v2 çalıştırması §4.5 Tablo 3b'dedir.

**Tablo 3. v0.1.0 (tarihsel) model yuvaları, erişim durumu ve çalıştırma**

| Yuva | Model | API | Durum | Tamamlanan çağrı |
|---|---|---|---|---:|
| Karar 1 (istenen) | Gemini Decision 1 | decisions | HTTP 429 kota sınırı | 0/120 |
| Karar 2 (istenen) | Jev 1.14 | decisions | HTTP 429 kota sınırı | 0/120 |
| Ucuz sohbet 1 (istenen) | GLM 5.3 Flash | text | HTTP 429 kota sınırı | 0/120 |
| Ucuz sohbet 2 (istenen) | Qwen3.8 Flash | text | HTTP 429 kota sınırı | 0/120 |
| Karar yedeği | Jev 1.13 Free | decisions | tamamlandı | 120/120 |
| Sohbet yedeği | SubQ Savant 1.4 Free | text | tamamlandı | 120/120 |

Bu tablo v0.1.0 dönemine aittir. v2'de istenen dört modelin tamamı çalıştırılmış
(Tablo 3b); v1'de HTTP 429 dönen GLM 5.3 Flash ve Qwen3.8 Flash v2 listesinde
yer almaz.

**Karar modeli istemi.** Her madde için modelden, düzeyleri `1`-`5` etiketli
bir `score` sorusu yanıtlaması istenir. Dönen olasılık dağılımında madde puanı
`Σ (etiket × olasılık)` beklenen değeriyle hesaplanır. API yanıtındaki
`value` alanı 0 tabanlı indeks olduğu için puanlamada kullanılmaz; `label`
alanı 1-5 puanına eşlenir.

**Sohbet modeli istemi.** Modele 13 madde, kısa açıklamalar ve 1-5 davranışsal
çıpalar Türkçe olarak verilir; yalnızca JSON döndürmesi istenir. Çağrı
maliyetini ve gecikmeyi azaltmak için 8 görüşme tek istemde toplu olarak
puanlanır; yanıt çözümlenemezse ilgili görüşmeler tekil istemlerle yeniden
denenir. Sohbet modeli tam sayı puan verir ve olasılık/güven değeri üretmez.
Çalıştırma sırasında sohbet çağrılarının gecikmesini azaltmak için 120 görev,
çift indeksinin 4'e bölümünden kalanına göre dört ayrık işçiye dağıtılmış ve her
işçi kendi 30 görevini en fazla 8'lik paketlerle puanlamıştır. Ham kayıtlar her
paketin görev kimliklerini listeler; bu nedenle fiilî paket bileşimi tek
süreçli sıralı bir çalıştırmadan farklıdır.

Her çağrı tek tekrarda (`repeat = 0`) alınmıştır; sıcaklık gibi örnekleme
parametreleri API varsayılanında bırakılmıştır. Ham yanıtlar
[`docs/results/raw/`](results/raw/) altında, satır düzeyi puanlar
[`docs/results/satir_duzeyi_v0.1.0.jsonl`](results/satir_duzeyi_v0.1.0.jsonl)
dosyasında saklanır.

#### 4.4 Analiz

Her çift için temiz ve kusurlu çağrının EAS-T toplam puanı hesaplanır.
**Algılama** kuralı, temiz toplam puanının kusurlu toplam puanından büyük
olmasıdır (`fark = temiz - kusurlu > 0`). Ek duyarlılık eşikleri `fark >= 0.5`
ve `fark >= 1.0` olarak raporlanır. Algılama oranları için Wilson (1927) %95
güven aralığı, ortalama farklar için 2000 tekrarlı bootstrap %95 güven aralığı
(tohum 2026) hesaplanır. Analizler kusur türü, alt ölçek ve 13 madde düzeyinde
kırılımlanır. Tüm çıktılar `valid_for_inference: false` taşır.

### 5. Bulgular

> **Arşiv notu (v0.1.0).** Bu alt bölümler önceki pilot çalışmanın
> bulgularını korur; güncel çalışmanın bulguları ana metnin §5 bölümündedir.

#### 5.1 Erişim durumu ve çalıştırma bütünlüğü

Aşağıdaki erişim ve çalıştırma özeti v0.1.0 (v1) çalıştırmasına aittir; v2'de
istenen dört modelin tamamı 120/120 tamamlanmıştır (bkz. §4.5 Tablo 3b ve §5.6).
v1 çalıştırmasında istenen dört modelin (Gemini Decision 1, Jev 1.14, GLM 5.3
Flash, Qwen3.8 Flash) her biri için yapılan deneme çağrısı HTTP 429 kota/kullanım sınırı hatasıyla
sonuçlandı; bu modeller için 0/120 çağrı tamamlanabildi (Tablo 3). Erişilebilir
iki yedek model için 120'şer çağrının tamamı yanıtlandı ve toplam 240 satır
(`valid_for_inference: false`) üretildi. Karar yedeği Jev 1.13 Free'de ortalama
çağrı süresi 0,43 saniye ve ortalama güven değeri 0,6712 iken, sohbet yedeği
SubQ Savant 1.4 Free'de görev başına ortalama süre 29,81 saniye (8'lik paket
süresinin görev sayısına bölümü) olarak kaydedildi; bu süreler farklı API
türlerine ve paketlemeye bağlı olduğundan doğrudan karşılaştırılamaz.

#### 5.2 Genel algılama ve puan farkları

**Tablo 4. Model düzeyinde EAS-T sonuçları**

| Model | Çağrı | Algılanan çift | Algılama oranı (Wilson %95 GA) | Temiz ort. (13-65) | Kusurlu ort. (13-65) | Ort. fark (bootstrap %95 GA) | Normalize fark (0-100) | Fark >= 0,5 | Fark >= 1,0 |
|---|---:|---:|---|---:|---:|---|---:|---:|---:|
| Jev 1.13 Free | 120 | 60/60 | %100,0 (%94,0–%100,0) | 50,18 | 36,37 | 13,81 (11,67–15,97) | 26,56 | 57/60 (%95,0) | 53/60 (%88,3) |
| SubQ Savant 1.4 Free | 120 | 60/60 | %100,0 (%94,0–%100,0) | 52,00 | 36,20 | 15,80 (13,63–17,90) | 30,38 | 60/60 (%100,0) | 60/60 (%100,0) |

Her iki model de 60 çiftin tamamında temiz çağrıya kusurlu çağrıdan daha yüksek
EAS-T toplam puanı verdi. Normalize puan ortalamaları Jev 1.13 Free'de temiz
için 71,50, kusurlu için 44,95; SubQ Savant 1.4 Free'de temiz için 75,00,
kusurlu için 44,62 oldu. Ortalama fark SubQ Savant 1.4 Free'de 1,99 puan daha
büyüktür; ancak bu fark iki modelin puanlama biçimi (olasılık ağırlıklı beklenen
değer ile tam sayı puan) ve çağrı düzeni (tekil ile toplu istem) arasındaki
farklardan ayrıştırılamaz.

Eşik duyarlılığı iki model arasında belirgin biçimde ayrışır: Jev 1.13 Free'de
`fark >= 0,5` koşulunu 57/60 çift (%95,0), `fark >= 1,0` koşulunu 53/60 çift
(%88,3) sağlarken, SubQ Savant 1.4 Free'de tüm çiftler (%100,0) her iki eşiği de
aşmıştır. Bu ayrışmanın kaynağı aşağıda kusur türü kırılımında görülmektedir.

#### 5.3 Kusur türüne göre sonuçlar

**Tablo 5. Kusur türü başına EAS-T ortalamaları ve algılama (her kusurda n = 12 çift)**

| Kusur | Jev temiz | Jev kusurlu | Jev fark | Jev >= 0,5 / >= 1,0 | SubQ temiz | SubQ kusurlu | SubQ fark | SubQ >= 0,5 / >= 1,0 |
|---|---:|---:|---:|---|---:|---:|---:|---|
| Küçümseyen / duyarsız ton | 50,15 | 28,09 | 22,06 | 12/12 · 12/12 | 51,75 | 29,25 | 22,50 | 12/12 · 12/12 |
| Empati ifadelerinin kaldırılması | 50,10 | 30,27 | 19,83 | 12/12 · 12/12 | 52,92 | 30,67 | 22,25 | 12/12 · 12/12 |
| İçi boş teselli / abartılı vaat | 50,22 | 33,73 | 16,49 | 12/12 · 12/12 | 51,75 | 35,50 | 16,25 | 12/12 · 12/12 |
| Erken kapatma | 50,14 | 40,48 | 9,67 | 12/12 · 12/12 | 52,17 | 38,67 | 13,50 | 12/12 · 12/12 |
| Aşırı konuşma / müşteriyi dinlememe | 50,30 | 49,30 | 0,99 | 9/12 · 5/12 | 51,42 | 46,92 | 4,50 | 12/12 · 12/12 |

Kusur türü düzeyinde de her iki model her kusurda 12/12 çiftte algılama
üretmiştir. Bununla birlikte fark büyüklüğü kusura göre sistematik olarak
değişir: en büyük fark küçümseyen/duyarsız tonda (Jev 22,06; SubQ 22,50) ve
empati ifadelerinin kaldırılmasında (Jev 19,83; SubQ 22,25); en küçük fark aşırı
konuşmada (Jev 0,99; SubQ 4,50) görülür. Jev 1.13 Free'de aşırı konuşma
çiftlerinde fark yalnızca 9/12 çiftte 0,5 puana, 5/12 çiftte 1,0 puana ulaşır;
yani toplam puan yönü doğru olsa da fark küçüktür. Erken kapatma da orta
düzeyde bir fark üretir (9,67 ve 13,50). İçi boş teselli kusurunda iki modelin
ortalamaları birbirine çok yakındır (16,49 ve 16,25).

#### 5.4 Alt ölçek ve madde düzeyi

**Tablo 6. Alt ölçek ortalamaları (temiz / kusurlu / ortalama fark)**

| Alt ölçek | Jev temiz | Jev kusurlu | Jev fark | SubQ temiz | SubQ kusurlu | SubQ fark |
|---|---:|---:|---:|---:|---:|---:|
| SI – Sosyal Etkileşim (4 madde) | 14,48 | 10,50 | 3,99 | 15,50 | 10,92 | 4,58 |
| CB – Bilişsel Davranış (5 madde) | 20,80 | 15,63 | 5,17 | 20,60 | 14,93 | 5,67 |
| EI – Duygusal Özdeşim (4 madde) | 14,90 | 10,25 | 4,65 | 15,90 | 10,35 | 5,55 |

Her iki modelde de en büyük ortalama fark Bilişsel Davranış alt ölçeğinde
(Jev 5,17; SubQ 5,67), en küçük fark ise Sosyal Etkileşim alt ölçeğinde (3,99 ve
4,58) ortaya çıkmıştır; EI farkı iki modelde de SI'dan yüksektir. Madde
düzeyinde en büyük fark her iki modelde `item_08` (müşterinin duygusunu doğru
çıkarıp yansıtma; Jev 1,98; SubQ 2,18) maddesindedir; onu `item_01` (Jev 1,87;
SubQ 1,80), `item_10` (Jev 1,43; SubQ 2,02) ve `item_13` (Jev 1,38; SubQ 1,87)
izler. En küçük farklar ise `item_04` (müşterinin olumlu duygusuna sıcak
karşılık; Jev 0,29; SubQ 0,27), `item_11` (öfke karşısında sakinlik; Jev 0,46;
SubQ 0,20) ve `item_05` (somut yardım adımı; Jev 0,38; SubQ 0,97)
maddelerindedir. Madde düzeyi ortalamaların tamamı özet JSON dosyasında
yer alır.

#### 5.5 Modeller arası ayrışma

Aynı görev için iki modelin toplam puanları arasındaki ortalama mutlak fark
2,86 puan, en büyük fark 9,16 puandır. Bu değer, iki yedek modelin aynı
transkripti farklı biçimde puanlayabildiğini gösterir; ancak tek bir tekrar ve
farklı istem biçimleriyle üretildiği için model kaynaklı ayrışma ile yöntem
kaynaklı ayrışma ayrıştırılamamıştır. Tüm kırılımlar, güven aralıkları ve ham
yanıtlar `docs/results/` altında açıktır.

Arşiv dosyaları:

- [`rubrics/eas_t_transcript_v1.json`](../rubrics/eas_t_transcript_v1.json)
- [`data/sentetik_cagri_ciftleri_v1.jsonl`](../data/sentetik_cagri_ciftleri_v1.jsonl), [`data/sentetik_cagri_ciftleri_v1_manifest.json`](../data/sentetik_cagri_ciftleri_v1_manifest.json)
- [`docs/results/ozet_v0.1.0.json`](results/ozet_v0.1.0.json), [`docs/results/model_durumu_v0.1.0.json`](results/model_durumu_v0.1.0.json), [`docs/results/satir_duzeyi_v0.1.0.jsonl`](results/satir_duzeyi_v0.1.0.jsonl), [`docs/results/cift_analizi_v0.1.0.jsonl`](results/cift_analizi_v0.1.0.jsonl)
