# Türkçe Çağrı Transkriptlerinde Empatinin Otomatik Ölçümü: EDÖ 2022'ye Dayalı EAS-T Uyarlaması ve Sentetik Çift Deneyi

**Yazar:** alikula37 · Bağımsız araştırma notu
**Sürüm:** v0.1.0 (ön baskı) · **Tarih:** 18 Aralık 2026
**Depo:** <https://github.com/alikula37/tr-empathy-bench> · **Pano:** <https://alikula37.github.io/tr-empathy-bench/>
**Veri ve kod:** Açık; tüm sonuçlar `valid_for_inference: false` taşır.

---

## Öz

**Giriş.** Türkçe çağrı merkezi transkriptlerinde empatinin otomatik olarak
ölçülmesi, dil modellerinin değerlendirici olarak kullanılmasıyla
yaygınlaşmaktadır; ancak kullanılan puanlama çerçevelerinin psikometrik
dayanağı ve çağrı bağlamına uygunluğu çoğu zaman açık değildir. **Amaç.** Bu
çalışma, yalnızca empati boyutunu ele alan, ölçülebilir ve denetlenebilir bir
sentetik karşılaştırma düzeneği kurmayı; Malakcıoğlu (2022) tarafından
geliştirilen 13 maddelik Empati Değerlendirme Ölçeği'nin (EDÖ; EAS) madde
yapısından türetilmiş bir transkript uyarlaması (EAS-T) önermeyi ve bu
uyarlamanın farklı dil modeli çağrılarında kontrollü empati kusurlarını ayırt
edip edemediğini incelemeyi amaçlar. **Yöntem.** 12 sentetik Türkçe çağrı
senaryosu ile beş empati kusuru (empati ifadelerinin kaldırılması, küçümseyen
ton, içi boş teselli, erken kapatma, aşırı konuşma) çaprazlanarak 60 dengeli
temiz/kusurlu çift (120 çağrı, tohum 2026) üretildi. EAS-T, EDÖ'nün 13
maddesini, 1-5 puanlamasını, ters madde olmaması özelliğini, alt ölçek
üyeliklerini ve toplama formülünü korur; ancak her madde transkriptte
gözlenebilir ajan davranışı olarak yeniden ifade edilmiştir. İstenen dört model
(iki karar modeli, iki ucuz sohbet modeli) kota sınırı nedeniyle çalıştırılamadı;
onların yerine erişilebilen iki yedek model (bir karar, bir sohbet modeli) 120
çağrının tamamında çalıştırıldı. **Bulgular.** İki yedek model de 60/60 çiftte
kusuru algıladı (%100,0; Wilson %95 GA %94,0–100,0). Ortalama EAS-T toplam
farkı Jev 1.13 Free'de 13,81 puan (temiz 50,18; kusurlu 36,37; bootstrap %95 GA
11,67–15,97), SubQ Savant 1.4 Free'de 15,80 puan (temiz 52,00; kusurlu 36,20;
GA 13,63–17,90) oldu. Fark en çok küçümseyen/duyarsız tonda (22,06 ve 22,50), en
az aşırı konuşmada (0,99 ve 4,50) gözlendi; Jev 1.13 Free'de aşırı konuşma
çiftlerinin yalnızca 5/12'si 1,0 puan eşiğine ulaştı. **Sınırlılıklar.** EAS-T
doğrulanmamış bir uyarlamadır; veri ve etiketler tamamen sentetiktir, insan
hakem doğrulaması yoktur ve istenen dört modelin tamamı çalıştırılamamıştır.
Sonuçlar gerçek çağrı merkezi performansı veya model sıralaması iddiası olarak
yorumlanamaz.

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
   getiren ve sınırlılıklarını açıkça taşıyan EAS-T v1 rubriği.
2. **Kontrollü sentetik veri:** 12 senaryo × 5 empati kusuru tasarımıyla 60
   dengeli çift (120 çağrı) üreten, tohumu sabit ve deterministik veri kümesi.
   Kusurlar yalnızca empati boyutuna dokunur; doğrulama, uyum veya politika
   boyutları için etiket üretilmez.
3. **Şeffaf model erişimi ve çalıştırma:** İstenen dört modelin erişim durumu
   (kota sınırı nedeniyle HTTP 429) açıkça kaydedilmiş; erişilebilen iki yedek
   model aynı rubrik, aynı istem ve aynı analiz hattıyla çalıştırılmıştır.
4. **Açık analiz ve pano:** Çift düzeyinde algılama oranları, Wilson güven
   aralıkları, bootstrap ortalama fark aralıkları, kusur/alt ölçek/madde
   kırılımları ve ham model yanıtları depoda izlenebilir biçimde sunulur.

## 2. Kuramsal ve Ölçümsel Arka Plan

### 2.1 Empati Değerlendirme Ölçeği (EDÖ, 2022)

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

### 2.2 Neden bir transkript uyarlaması?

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

## 3. Yöntem

### 3.1 EAS-T v1 rubriği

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

### 3.2 Sentetik veri kümesi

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

### 3.3 Modeller ve çalıştırma

Deney için iki karar API'si modeli ve iki ucuz sohbet modeli istendi. Tüm
çağrılar OpenCode CLI üzerinden yapıldı; model yapılandırması
[`configs/models.json`](../configs/models.json) dosyasındadır. İstenen modeller
bir deneme çağrısıyla sınandı; dördü de sağlayıcının kullanım/kota sınırı
nedeniyle HTTP 429 döndürdü. Bu nedenle aynı yuvalar için erişilebilir iki
yedek model çalıştırıldı: karar yuvası için Jev 1.13 Free, sohbet yuvası için
SubQ Savant 1.4 Free. Çalıştırılan modeller asıl istenen modellerle birebir
aynı değildir; bu durum sonuçların yorumlanmasında temel bir sınırlılıktır.

**Tablo 3. Model yuvaları, erişim durumu ve çalıştırma**

| Yuva | Model | API | Durum | Tamamlanan çağrı |
|---|---|---|---|---:|
| Karar 1 (istenen) | Gemini Decision 1 | decisions | HTTP 429 kota sınırı | 0/120 |
| Karar 2 (istenen) | Jev 1.14 | decisions | HTTP 429 kota sınırı | 0/120 |
| Ucuz sohbet 1 (istenen) | GLM 5.3 Flash | text | HTTP 429 kota sınırı | 0/120 |
| Ucuz sohbet 2 (istenen) | Qwen3.8 Flash | text | HTTP 429 kota sınırı | 0/120 |
| Karar yedeği | Jev 1.13 Free | decisions | tamamlandı | 120/120 |
| Sohbet yedeği | SubQ Savant 1.4 Free | text | tamamlandı | 120/120 |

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

### 3.4 Analiz

Her çift için temiz ve kusurlu çağrının EAS-T toplam puanı hesaplanır.
**Algılama** kuralı, temiz toplam puanının kusurlu toplam puanından büyük
olmasıdır (`fark = temiz - kusurlu > 0`). Ek duyarlılık eşikleri `fark >= 0.5`
ve `fark >= 1.0` olarak raporlanır. Algılama oranları için Wilson (1927) %95
güven aralığı, ortalama farklar için 2000 tekrarlı bootstrap %95 güven aralığı
(tohum 2026) hesaplanır. Analizler kusur türü, alt ölçek ve 13 madde düzeyinde
kırılımlanır. Tüm çıktılar `valid_for_inference: false` taşır.

## 4. Bulgular

### 4.1 Erişim durumu ve çalıştırma bütünlüğü

İstenen dört modelin (Gemini Decision 1, Jev 1.14, GLM 5.3 Flash, Qwen3.8 Flash)
her biri için yapılan deneme çağrısı HTTP 429 kota/kullanım sınırı hatasıyla
sonuçlandı; bu modeller için 0/120 çağrı tamamlanabildi (Tablo 3). Erişilebilir
iki yedek model için 120'şer çağrının tamamı yanıtlandı ve toplam 240 satır
(`valid_for_inference: false`) üretildi. Karar yedeği Jev 1.13 Free'de ortalama
çağrı süresi 0,43 saniye ve ortalama güven değeri 0,6712 iken, sohbet yedeği
SubQ Savant 1.4 Free'de görev başına ortalama süre 29,81 saniye (8'lik paket
süresinin görev sayısına bölümü) olarak kaydedildi; bu süreler farklı API
türlerine ve paketlemeye bağlı olduğundan doğrudan karşılaştırılamaz.

### 4.2 Genel algılama ve puan farkları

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

### 4.3 Kusur türüne göre sonuçlar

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

### 4.4 Alt ölçek ve madde düzeyi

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

### 4.5 Modeller arası ayrışma

Aynı görev için iki modelin toplam puanları arasındaki ortalama mutlak fark
2,86 puan, en büyük fark 9,16 puandır. Bu değer, iki yedek modelin aynı
transkripti farklı biçimde puanlayabildiğini gösterir; ancak tek bir tekrar ve
farklı istem biçimleriyle üretildiği için model kaynaklı ayrışma ile yöntem
kaynaklı ayrışma ayrıştırılamamıştır. Tüm kırılımlar, güven aralıkları ve ham
yanıtlar `docs/results/` altında açıktır.

## 5. Tartışma

### 5.1 Ölçümün yorumu

Bu deneyin sonuçları her şeyden önce **sentetik kurgunun** özelliklerini
yansıtır. Kusurlu sürümler, temiz sürümle aynı şablonun empatiyle ilgili
cümlelerinin çıkarılması, değiştirilmesi veya kesilmesiyle üretilmiştir. Bu
nedenle kusurlu çağrılarda empati göstergeleri ya yoktur ya da açıkça
olumsuzdur; temiz çağrılarda ise birden fazla empati ifadesi bulunur. Yüksek
algılama oranı, modelin gerçek çağrılardaki ince, bağlama gömülü veya kısmen
empatik ifadeleri ayırt edebildiği anlamına gelmez.

İkinci olarak, EAS-T toplam puanı 13 maddenin basit toplamıdır. Tek bir
maddedeki fark, toplam algılama kuralını (`fark > 0`) tetiklemek için yeterlidir.
Bu nedenle "algılama oranı" bir çiftin tüm boyutlarda tutarlı biçimde
puanlandığını değil, toplamda en az bir puan farkı oluştuğunu gösterir. Farkın
büyüklüğü (ortalama fark ve normalize fark) bu yüzden algılama oranından daha
bilgilendiricidir; ancak o da 13 maddenin ortak duyarlılığına bağlıdır.

Üçüncü olarak, EDÖ'nün özgün psikometrik nitelikleri (iç tutarlılık, test-tekrar
test, eşzamanlı geçerlik) **bu uyarlamaya taşınamaz**. Öz-bildirim maddeleri
bireyin içsel eğilimini ölçerken EAS-T maddeleri ajanın sözlü davranışını
puanlar. Dolayısıyla EAS-T puanları "ajanın empati düzeyi" değil, "seçilen
çıpalara göre transkriptte gözlenen empatik davranış göstergelerinin toplamı"
olarak okunmalıdır.

### 5.2 Model karşılaştırması ve puanlama biçimi

Karar modeli, her madde için olasılık dağılımı üretir ve puan beklenen değerle
sürekli hale gelir. Sohbet modeli ise tam sayı puanlar verir; bu nedenle iki
modelin puan dağılımları ve fark büyüklükleri doğrudan karşılaştırılabilir
değildir. Ayrıca sohbet modeli 8 görüşmeyi tek istemde puanladığı için
görüşmeler arası bağlam etkisi veya sıra etkisi oluşabilir; karar modeli her
görüşmeyi ayrı çağrıda puanlar. Bu fark, gözlenen ayrışmanın bir bölümünü
açıklayabilir ve gelecekteki çalışmalarda tekil çağrı ile toplu çağrı
karşılaştırması yapılmasını gerektirir.

Kota sınırı nedeniyle istenen dört modelin hiçbiri çalıştırılamamıştır. Bu
durum, bulguların yalnızca iki yedek modele ait olduğu ve asıl model
karşılaştırmasının yapılamadığı anlamına gelir. Kota sıfırlandığında aynı veri
kümesi, rubrik ve betiklerle dört istenen model çalıştırıldığında sonuçlar
yeniden üretilebilir; depodaki durum dosyası bu erişim engelini açıkça
belgelemektedir.

### 5.3 Neden yalnızca empati?

Çağrı kalitesi çok boyutludur: doğru bilgi verme, kimlik doğrulama, uyum,
politika sınırları ve empati birbirinden farklı yapılardır. Bu boyutları tek bir
puanda birleştirmek, hangi modelin hangi boyutta zayıf olduğunu görünmez kılar
ve empati puanını diğer davranışlarla karıştırır. Bu çalışmada yalnızca empati
boyutunun ele alınması, ölçümün yorumlanabilirliğini artırmak içindir; diğer
boyutların önemsiz olduğu iddia edilmemektedir. Gelecekteki çalışmalar her
boyut için ayrı, doğrulanmış rubrikler geliştirebilir.

## 6. Sınırlılıklar

1. **EAS-T doğrulanmamıştır.** Uzman içerik geçerliği, bilişsel görüşme, faktör
   yapısı, iç tutarlılık, test-tekrar test ve insan hakem uyumu
   çalışılmamıştır.
2. **Sentetik veri ve etiketler.** 60 çift tek bir tohumla üretilmiştir; doğal
   empati kusurlarını temsil etmez. Alt grup başına 12 çift olduğu için kusur
   türü karşılaştırmalarında belirsizlik yüksektir.
3. **Yüzeysel ipuçları.** Erken kapatma çağrı uzunluğunu, aşırı konuşma uzun
   monologları, empati ifadelerinin kaldırılması ise işaretçi sözcüklerin
   yokluğunu değiştirir. Modeller bu ipuçlarına dayanarak ayrım yapabilir.
4. **Model erişimi.** İstenen dört model HTTP 429 nedeniyle çalıştırılamamıştır;
   yedek modeller asıl modellerin birebir karşılığı değildir.
5. **Tek tekrar.** Her çağrı bir kez yapılmıştır; örnekleme varyansı, sıcaklık
   etkisi ve istem duyarlılığı incelenmemiştir.
6. **Toplu sohbet istemi.** Sohbet modeli 8 görüşmeyi tek istemde puanlar; bu
   durum görüşmeler arası etkileşim yaratabilir.
7. **Kapsam.** Uyum, doğrulama, doğru politika, satış veya çözüm kalitesi
   ölçülmez; bunlar için etiket yoktur.
8. **Genellenebilirlik.** Sonuçlar gerçek çağrı merkezi performansı, çalışan
   değerlendirmesi veya klinik ölçüm için kullanılamaz.

## 7. Etik ve Veri Beyanı

Bu çalışmada insan katılımcı, gerçek müşteri verisi veya kişisel veri
kullanılmamıştır; veri kümesi tamamen şablon tabanlı sentetik üretimdir. Adlar,
hesap haneleri ve tarihler kurgusaldır; şirket veya marka adı içermez. İnsan
katılımcı olmadığı için etik kurul onayı gerektiren bir insan araştırması
değildir; buna karşılık insan hakem doğrulaması da yapılmamıştır. Kaynak kod
MIT lisanslıdır; EDÖ'den türeyen rubrik dosyaları CC BY-NC 4.0 kapsamındadır.
Ayrıntılar `NOTICE.md` dosyasındadır.

## 8. Sonuç ve Gelecek Çalışmalar

Bu çalışma, Türkçe çağrı transkriptlerinde yalnızca empati boyutunu hedefleyen,
EDÖ 2022'nin 13 maddelik yapısına dayanan ve tüm sınırlılıklarını açıkça taşıyan
bir ölçüm ve karşılaştırma düzeneği sunmuştur. Sentetik kontrollü çiftlerde
erişilebilir iki yedek modelin puanları incelenmiş; istenen dört modelin kota
engeli nedeniyle çalıştırılamadığı şeffaf biçimde kaydedilmiştir. Bulgular
ölçüm aracının geçerliği veya modellerin genel empati performansı hakkında
değil, yalnızca bu sentetik kurgudaki davranışları hakkında bilgi verir.

Gelecek çalışmalar için öneriler:

- EAS-T maddeleri için uzman içerik geçerliği, bilişsel görüşme ve insan hakem
  uyumu çalışmaları yürütmek;
- Gerçek çağrı transkriptlerinden anonimleştirilmiş, doğal empati kusurları
  içeren bir test seti oluşturmak;
- İstenen dört modeli ve ek açık ağırlıklı modelleri kota sıfırlandığında aynı
  betiklerle çalıştırmak; tekrar sayısını artırarak örnekleme varyansını
  raporlamak;
- Tekil ve toplu sohbet istemlerini karşılaştırmak, istem duyarlılığını
  incelemek;
- Empati dışındaki boyutlar için ayrı rubrikler geliştirerek kapsamı
  genişletmek.

## Kaynaklar

- Malakcıoğlu, C. (2022). Empathy Assessment Scale. *Northern Clinics of
  Istanbul*, 9(4), 358-366. https://doi.org/10.14744/nci.2022.55649
  (PMID: 36276566; PMC: PMC9514084; CC BY-NC 4.0).
- Wilson, E. B. (1927). Probable inference, the law of succession, and
  statistical inference. *Journal of the American Statistical Association*,
  22(158), 209-212. https://doi.org/10.1080/01621459.1927.10502953

## Ekler

- **Ek A – Özgün EDÖ 2022:** [`rubrics/eas_2022.json`](../rubrics/eas_2022.json)
- **Ek B – EAS-T v1 rubriği ve 1-5 çıpaları:** [`rubrics/eas_t_transcript_v1.json`](../rubrics/eas_t_transcript_v1.json)
- **Ek C – Sentetik veri kümesi ve manifest:** [`data/sentetik_cagri_ciftleri_v1.jsonl`](../data/sentetik_cagri_ciftleri_v1.jsonl), [`data/sentetik_cagri_ciftleri_v1_manifest.json`](../data/sentetik_cagri_ciftleri_v1_manifest.json)
- **Ek D – Sonuç özeti ve ham kayıtlar:** [`docs/results/ozet_v0.1.0.json`](results/ozet_v0.1.0.json), [`docs/results/model_durumu_v0.1.0.json`](results/model_durumu_v0.1.0.json), [`docs/results/satir_duzeyi_v0.1.0.jsonl`](results/satir_duzeyi_v0.1.0.jsonl)
- **Ek E – İstem ve puanlama kodu:** [`src/empathy_bench/prompt.py`](../src/empathy_bench/prompt.py), [`src/empathy_bench/scoring.py`](../src/empathy_bench/scoring.py)
