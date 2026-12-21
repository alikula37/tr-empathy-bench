# tr-empathy-bench

**Türkçe çağrı transkriptlerinde yalnızca empati ölçümü için sentetik ve
yarı-sentetik karşılaştırma düzeneği, EAS-T (EDÖ 2022 transkript uyarlaması)
rubrikleri, deney sonuçları ve kör insan hakem altyapısı.**

- Statik pano: <https://alikula37.github.io/tr-empathy-bench/>
- Makale (Türkçe): [`docs/makale.md`](docs/makale.md)
- Veri kartı: [`docs/veri_karti.md`](docs/veri_karti.md)
- İnsan hakem protokolü: [`docs/insan_hakem_protokolu.md`](docs/insan_hakem_protokolu.md)
- Otomatik özet (v0.1.0): [`docs/sonuclar/otomatik_ozet.md`](docs/sonuclar/otomatik_ozet.md)
- Otomatik özet (v0.2.0): [`docs/sonuclar/otomatik_ozet_v0.2.0.md`](docs/sonuclar/otomatik_ozet_v0.2.0.md)
- Tez önerisi: [`docs/tez_onerisi.md`](docs/tez_onerisi.md)

> **Sürüm notu (v0.2.0).** v0.2.0, v0.1.0'daki veri kümesini, EAS-T v1 rubriğini
> ve görgül sonuçları değiştirmeden korur. Ek olarak gerçekçi/yarı-sentetik v2
> veri kümesini (60 çift / 120 çağrı, tohum 2026), sıra alma ve ASR kurallarını
> içeren EAS-T v2 rubriğini, kör insan hakem formu/uyum analizi altyapısını ve
> v2 üzerinde istenen dört modelin çalıştırmasını (her model 120/120 görev;
> toplam 480 satır) ekler. v2 model listesi `configs/models_v2.json`
> dosyasındadır; ucuz sohbet yuvalarında GLM 5.3 Flash ve Qwen3.8 Flash yerine
> **Hy4 flash** ve **MiMo-V2.6-Flash** kullanılmıştır. v2 sonuçları
> tanımlayıcıdır, insan hakem doğrulaması yoktur ve tüm çıktılar
> `valid_for_inference: false` taşır.

> **Önemli uyarı — `valid_for_inference: false`**
>
> 1. Buradaki ölçüm **yalnızca empati** ile ilgilidir. Uyum/uyumsuzluk, kimlik
>    doğrulama, yanlış politika, satış veya çözüm kalitesi gibi boyutlar kapsam
>    dışıdır ve veri kümesinde bu boyutlar için etiket yoktur.
> 2. Özgün **Empati Değerlendirme Ölçeği (EDÖ; İng. Empathy Assessment Scale,
>    EAS; Malakcıoğlu, 2022)** 13 maddelik, 1-5 Likert puanlanan, ters maddesi
>    olmayan bir **öz-bildirim** ölçeğidir: bireylerin kendi empati eğilimlerini
>    bildirdiği bir ölçektir; çağrı transkripti değerlendirmek için
>    geliştirilmemiştir.
> 3. Bu depodaki **EAS-T**, o 13 maddenin ve toplama formülünün tarafımızca
>    yapılmış bir **transkript uyarlamasıdır**. Psikometrik doğrulaması yoktur,
>    uzman hakem veya insan değerlendirmesiyle doğrulanmamıştır ve özgün EDÖ'nün
>    geçerliği bu uyarlamaya taşınamaz.
> 4. v1 veri kümesi tamamen **sentetiktir**; etiketler kontrollü kusur enjeksiyonuyla
>    üretilmiştir. v2 veri kümesi ise gerçek müşteri şikayeti senaryolarından
>    soyutlanarak oluşturulmuş özgün vaka tohumları ve kural tabanlı ASR/diyalog
>    gürültüsü ile üretilmiş **yarı-sentetik/gerçekçi** bir derlemdir (PII maskeli,
>    kurallı kusur enjeksiyonlu). İnsan hakem etiketi, gerçek çağrı verisi veya
>    saha doğrulaması yoktur; insan hakem altyapısı yalnızca hazırdır.
> 5. Tüm özet çıktılar `valid_for_inference: false` taşır. Sonuçlar gerçek çağrı
>    merkezi performansı, model sıralaması veya genellenebilirlik iddiası olarak
>    yorumlanamaz.

## 1. Araştırma sorusu

Aynı senaryonun temiz ve yalnızca empatiyle ilgili bir kusur enjekte edilmiş
sürümü karşılaştırıldığında, farklı türdeki dil modelleri EAS-T toplam puanında
bir fark üretiyor mu? Üretilen fark kusur türüne ve alt ölçeklere göre nasıl
değişiyor?

## 2. Ölçüm: EDÖ 2022 ve EAS-T

### 2.1 Özgün EDÖ (2022)

- Kaynak: Malakcıoğlu, C. (2022). *Empathy Assessment Scale*. Northern Clinics
  of Istanbul, 9(4), 358-366. DOI:
  [10.14744/nci.2022.55649](https://doi.org/10.14744/nci.2022.55649);
  PMID: 36276566; PMC: PMC9514084; lisans: CC BY-NC 4.0.
- 13 madde, 5'li Likert: `1=Hiçbir zaman`, `2=Nadiren`, `3=Bazen`,
  `4=Çoğunlukla`, `5=Her zaman`.
- **Ters puanlanan madde yoktur.** Toplam puan 13 maddenin toplamıdır (13-65).
- Alt ölçekler:
  - **SI – Sosyal Etkileşim** (4 madde): 1, 4, 10, 12 (4-20)
  - **CB – Bilişsel Davranış** (5 madde): 2, 5, 6, 8, 11 (5-25)
  - **EI – Duygusal Özdeşim** (4 madde): 3, 7, 9, 13 (4-20)
- Özgün makalede 651 tıp öğrencisiyle üç faktörlü yapı doğrulanmış; Cronbach
  alfa toplam için 0,845, SI için 0,696, CB için 0,802, EI için 0,964 olarak
  raporlanmıştır. Bu değerler **öz-bildirim formu** için geçerlidir; bu
  depodaki EAS-T için değildir.

Özgün maddeler ve künye: [`rubrics/eas_2022.json`](rubrics/eas_2022.json).

### 2.2 EAS-T transkript uyarlaması (v1)

`rubrics/eas_t_transcript_v1.json`, her EDÖ maddesini çağrı transkriptinde
gözlenebilir bir ajan davranışına çevirir. Özgün madde numaraları ve alt ölçek
üyelikleri korunur; her madde 1-5 arası tam sayı olarak puanlanır, ters madde
yoktur ve toplam yine 13 maddenin toplamıdır. Yalnızca raporlamayı
kolaylaştırmak için doğrusal bir 0-100 dönüşümü kullanılır:

```text
EAS-T_toplam = item_01 + item_02 + ... + item_13        (13-65)
EAS-T_100    = ((EAS-T_toplam - 13) / 52) * 100           (0-100)
SI = item_01 + item_04 + item_10 + item_12
CB = item_02 + item_05 + item_06 + item_08 + item_11
EI = item_03 + item_07 + item_09 + item_13
```

Her madde için 1-5 çıpaları (ne zaman 1, ne zaman 5 verileceği) rubrik
dosyasında tanımlıdır. İstemlerde modelden yalnızca madde puanları istenir;
toplam ve alt ölçek puanları analiz betiği tarafından hesaplanır.

> EAS-T bu depo kapsamında geliştirilmiş deneysel bir uyarlamadır. Geçerlik,
> güvenirlik, uzman içerik geçerliği veya insan hakem uyumu çalışması
> yapılmamıştır. Özgün EDÖ'nün transkriptler için geçerli olduğu iddia edilemez.

### 2.3 EAS-T v2 (sıra alma ve ASR kuralları)

`rubrics/eas_t_transcript_v2.json`, v1'in 13 maddesini, alt ölçek üyeliklerini,
ters puanlama olmamasını ve 13-65 toplama formülünü aynen korur (`supersedes:
eas_t_transcript_v1`). İki ek kural getirir:

- **Sıra alma:** SI ve CB maddelerinin 1-5 çıpaları söz kesme, konuşma alanı
  bırakmama ve uzun monolog kurmayı açıkça cezalandırır. Müşterinin sözünü kesme
  veya görüşmeyi domine eden monolog varsa ilgili maddelerde en fazla 2 puan
  verilir; 4-5 puan için müşteriye konuşma alanı bırakma ve aktif dinleme kanıtı
  aranır.
- **ASR toleransı:** Transkript otomatik konuşma tanıma çıktısı olabilir; imla,
  noktalama, büyük/küçük harf, dolgu sözcükleri ve küçük sözcük sırası hataları
  empati puanını düşürmemelidir. Bu kural rubrik yönergesine ve sistem istemine
  (`src/empathy_bench/prompt.py`) eklenmiştir.

v1 rubriği arşiv olarak değiştirilmeden korunur; v1 sonuçları v1 rubriğiyle
üretilmiştir.

## 3. Veri kümeleri (v1 ve v2)

### 3.1 v1: şablon tabanlı sentetik veri kümesi

`data/sentetik_cagri_ciftleri_v1.jsonl` — **60 çift / 120 çağrı**, tohum 2026.

| Boyut | Tasarım |
|---|---|
| Senaryolar (12) | faturalama anlaşmazlığı, internet kesintisi, tarife değişimi, cihaz taksiti, iptal görüşmesi, numara taşıma, yurt dışı ücreti, SIM kaybı, ödeme planı, adil kullanım, cihaz garantisi, şikâyet yükseltme |
| Empati kusurları (5) | `missing_empathy` (empati ifadelerini kaldırma), `dismissive_tone` (küçümseyen ton), `empty_reassurance` (içi boş teselli/abartılı vaat), `premature_close` (erken kapatma), `overtalk` (aşırı konuşma/müşteriyi dinlememe) |
| Denge | Her senaryo 5 çift (her kusurdan 1); her kusur 12 çift |
| Kontrol | Her çift aynı senaryonun `clean` ve `defect` sürümünden oluşur; tek fark enjekte edilen empati kusurudur |

Ayrıntılı veri kartı: [`docs/veri_karti.md`](docs/veri_karti.md). Veri tamamen
şablon tabanlıdır; gerçek çağrı, müşteri, çalışan veya şirket adı içermez.
Kimlik doğrulama replikleri şablonlarda gerçekçilik için bulunur, ancak temiz
ve kusurlu sürümde aynıdır ve kusur enjeksiyonuna dahil değildir.

### 3.2 v2: gerçekçi/yarı-sentetik veri kümesi

`data/gercekci_cagri_ciftleri_v2.jsonl` — **60 çift / 120 çağrı**, tohum 2026,
`valid_for_inference: false`, `human_validation: false`.

v2, gerçek müşteri şikayeti senaryolarından soyutlanarak oluşturulmuş 12 özgün,
PII maskeli yerel vaka tohumundan (`data/seeds/v2_case_seeds.jsonl`) ve kural
tabanlı ASR/diyalog gürültüsünden üretilmiş yarı-sentetik/gerçekçi bir derlemdir.
Hiçbir üçüncü taraf veri kümesi kullanılmaz; tüm üretim deterministik ve yereldir.

| Boyut | Tasarım |
|---|---|
| Vaka tohumları (12) | faturalama, teknik destek, satış, teslimat, abonelik, ödeme, satış sonrası, kamu hizmeti, rezervasyon, sigorta, iletişim alanlarından özgün senaryolar (`seed_01` … `seed_12`) |
| Diyalog yapısı | 8-12 tur; her turda `[dd:ss]` zaman damgası, `MÜŞTERİ`/`TEMSİLCİ` etiketi, kimlik doğrulama akışı |
| Empati kusurları (5) | v1 ile aynı anahtarlar; bağlama uygun, gri alan kusur enjeksiyonu: prosedür okuma, kibar görünen küçümseyici ton, somut adım yerine genel teselli, erken kapatma, söz kesme + monolog |
| ASR/diyalog gürültüsü | dolgu sözcükleri, noktalama eksiltme, harf düşürme, sözcük tekrarı, kesik cümleler |
| PII maskeleme | `src/empathy_bench/pii_masker.py` ile deterministik: `[MÜŞTERİ_ADI]`, `[TCKN]`, `[TELEFON]`, `[TUTAR]`, `[IBAN]`, `[E_POSTA]`, `[SON_DORT_HANE]` |
| Kontrol | Aynı vaka tohumunun temiz çağrısı beş çiftte birebir aynıdır; çift içi fark yalnızca hedeflenen kusurdan kaynaklanır |

v2 veri kümesi `scripts/generate_realistic_dataset.py` ile deterministik olarak
yeniden üretilir; ayrıntılar [`docs/veri_karti.md`](docs/veri_karti.md) ve
`data/gercekci_cagri_ciftleri_v2_manifest.json` dosyalarındadır. v2 üzerinde
istenen dört model 21 Aralık 2026'da çalıştırılmıştır (480 satır); sonuçlar
`docs/results/satir_duzeyi_v0.2.0.jsonl`, `docs/results/ozet_v0.2.0.json` ve
ham yanıtlar `docs/results/raw_v0.2.0/` altındadır.

### 3.3 İnsan hakem altyapısı (v2 pilot)

`scripts/export_annotation_batch.py`, v2 verisinden tabakalı ve kör bir örneklem
seçer (varsayılan 40 çağrı: 20 temiz, 20 kusurlu; her kusur türünden 4 çağrı).
Formda `pair_id`, `condition`, `defect`, `scenario` veya model puanı bulunmaz;
eşleme ayrı `kor_anahtar.json` dosyasında tutulur. `scripts/evaluate_human_agreement.py`
sıralı Krippendorff alfası, Cohen kappası (çok hakemli durumda çift ortalaması)
ve isteğe bağlı model–hakem Spearman korelasyonunu hesaplar. Ön eşikler alfa ≥
0,67, kappa ≥ 0,60, rho ≥ 0,70'tir; bu eşikler `valid_for_inference: false`
bayrağını otomatik olarak kaldırmaz. v0.2.0 itibarıyla hakem verisi yoktur;
protokol [`docs/insan_hakem_protokolu.md`](docs/insan_hakem_protokolu.md)
dosyasındadır.

## 4. Deney düzeneği

### 4.1 Modeller

İstemler ve çağrı yanıtları izlenebilirlik için OpenCode CLI
(`opencode api post ...`) üzerinden alınır; depoda kimlik bilgisi veya API
anahtarı tutulmaz.

#### 4.1.1 Güncel model durumu — v0.2.0 (21 Aralık 2026)

v2 yarı-sentetik veri kümesi için model listesi
[`configs/models_v2.json`](configs/models_v2.json) dosyasında tutulur. İstenen
dört modelin tamamı 21 Aralık 2026'da v2 veri kümesi ve EAS-T v2 rubriğiyle
çalıştırılmış, 4/4 model 120/120 görevi tamamlamıştır (toplam 480 satır). Tüm
v2 çıktıları `valid_for_inference: false` taşır ve insan hakem doğrulaması
yoktur. Durum kaydı:
[`docs/results/model_durumu_v0.2.0.json`](docs/results/model_durumu_v0.2.0.json).

| Yuva | İstenen model | API | Rol | Çalıştırma durumu (v0.2.0) |
|---|---|---|---|---|
| Karar 1 | Gemini Decision 1 (`opencode-go/gemini-decision-1`) | decisions | decision | `completed` — 120/120 |
| Karar 2 | Jev 1.14 (`opencode-go/jev-1.14`) | decisions | decision | `completed` — 120/120 |
| Ucuz sohbet 1 | Hy4 flash (`opencode-go/hy4-flash`) | text | chat | `completed` — 120/120 (GLM 5.3 Flash yerine) |
| Ucuz sohbet 2 | MiMo-V2.6-Flash (`opencode-go/mimo-v2.6-flash`) | text | chat | `completed` — 120/120 (Qwen3.8 Flash yerine) |
| Yedek karar | Jev 1.13 Free (`opencode/jev-1.13-free`) | decisions | decision | v2'de çalıştırılmadı |
| Yedek sohbet | SubQ Savant 1.4 Free (`opencode-go/subq-savant-1.4-free`) | text | chat | v2'de çalıştırılmadı |

Ucuz sohbet yuvalarında GLM 5.3 Flash ve Qwen3.8 Flash yerine **Hy4 flash** ve
**MiMo-V2.6-Flash** kullanılmıştır; karar yuvaları v1 ile aynıdır. Bu seçim, v2
çalıştırmasının v1 sonuçlarıyla karıştırılmaması için ayrı bir model listesi
olarak tanımlanmıştır. Sonuçlar ayrı dosyalarda tutulur:
[`docs/results/satir_duzeyi_v0.2.0.jsonl`](docs/results/satir_duzeyi_v0.2.0.jsonl),
[`docs/results/model_durumu_v0.2.0.json`](docs/results/model_durumu_v0.2.0.json),
[`docs/results/ozet_v0.2.0.json`](docs/results/ozet_v0.2.0.json),
[`docs/results/cift_analizi_v0.2.0.jsonl`](docs/results/cift_analizi_v0.2.0.jsonl)
ve `docs/results/raw_v0.2.0/`.

#### 4.1.2 v0.1.0 tarihsel model durumu

> **Tarihsel kayıt (v0.1.0).** Aşağıdaki tablo ve HTTP 429 anlatısı yalnızca
> v0.1.0 çalıştırmasına aittir; v2'nin güncel durumunu yansıtmaz. v1 model
> listesi [`configs/models.json`](configs/models.json) dosyasındadır ve v1
> sonuçları değiştirilmeden korunur.

`configs/models.json` v1 için istenen dört modeli ve erişilebilir yedekleri
tanımlar.

| Yuva | İstenen model | API | Rol | Çalıştırma durumu (v0.1.0) |
|---|---|---|---|---|
| Karar 1 | Gemini Decision 1 (`opencode-go/gemini-decision-1`) | decisions | decision | `unavailable` — HTTP 429 kota/kullanım sınırı, 0/120 |
| Karar 2 | Jev 1.14 (`opencode-go/jev-1.14`) | decisions | decision | `unavailable` — HTTP 429 kota/kullanım sınırı, 0/120 |
| Ucuz sohbet 1 | GLM 5.3 Flash (`opencode-go/glm-5.3-flash`) | text | chat | `unavailable` — HTTP 429 kota/kullanım sınırı, 0/120 |
| Ucuz sohbet 2 | Qwen3.8 Flash (`opencode-go/qwen3.8-flash`) | text | chat | `unavailable` — HTTP 429 kota/kullanım sınırı, 0/120 |
| Yedek karar | Jev 1.13 Free (`opencode/jev-1.13-free`) | decisions | decision | `completed` — 120/120 (Jev 1.14 yerine çalıştırıldı) |
| Yedek sohbet | SubQ Savant 1.4 Free (`opencode-go/subq-savant-1.4-free`) | text | chat | `completed` — 120/120 (ikinci ucuz sohbet modeli yerine çalıştırıldı) |

İstenen dört model 18 Aralık 2026 tarihinde birer deneme çağrısıyla sınandı ve
sağlayıcı kota sınırı nedeniyle HTTP 429 döndürdü; bu durum
[`docs/results/model_durumu_v0.1.0.json`](docs/results/model_durumu_v0.1.0.json)
dosyasında kayıtlıdır. Bu nedenle **v0.1.0'da istenen dört modelli tam deney
tamamlanamamıştır**; v1 görgül sonuçları yalnızca iki erişilebilir yedek model
içindir. Kota sıfırlandığında istenen modeller aynı betikle çalıştırılabilir.

### 4.2 Puanlama

- **Karar modelleri (`decisions`):** 13 madde, her biri 1-5 düzey etiketli
  `score` sorusu olarak sorulur. Model bir olasılık dağılımı döndürür. Madde
  puanı, etiketli olasılıkların beklenen değeridir:
  `Σ (etiket × olasılık)`; burada etiket 1-5 arası puandır. (API'deki 0 tabanlı
  `value` alanı değil, `label` alanı kullanılır.)
- **Sohbet modelleri (`text`):** 13 madde ve çıpaları içeren Türkçe istemle
  JSON yanıtı istenir. Çağrı yükünü azaltmak için 8 görüşme tek istemde
  toplu olarak puanlanır; toplu yanıt çözümlenemezse ilgili görüşmeler tekil
  istemlerle yeniden denenir. Sohbet modeli puanları tam sayıdır ve güven
  değeri üretmez.
- **Çalıştırma notu:** v1 sohbet modelinin 120 görevi, gecikmeyi azaltmak için
  çift indeksine göre dört ayrık işçiye bölünmüş (her işçide 30 görev) ve her
  işçi kendi görevlerini en fazla 8'lik paketlerle puanlamıştır. Ham kayıtlar
  her paketin görev kimliklerini içerir. Betikle tekil çalıştırma aynı
  görevleri sıralı işler; paket bileşimi ham kayıttakinden farklı olabilir.
  v2 çalıştırması sıralı ve 8'lik paketlerle yapılmıştır; `run_experiment.py`
  daha önce tamamlanmış görevleri atlayarak kesintiden sonra devam edebilir.

### 4.3 Analiz

- Algılama kuralı: aynı çiftte `EAS-T_toplam(clean) > EAS-T_toplam(defect)`
  ise kusur algılanmış sayılır (`fark > 0`). Duyarlılık için `fark >= 0.5` ve
  `fark >= 1.0` eşikleri de raporlanır.
- Algılama oranları için Wilson %95 güven aralığı; ortalama farklar için 2000
  tekrarlı bootstrap %95 güven aralığı (tohum 2026).
- Sonuçlar kusur türü, alt ölçek ve 13 madde düzeyinde özetlenir.
- Her çağrı tek tekrarda (`repeat=0`) çalıştırılmıştır; örnekleme varyansı veya
  sıcaklık duyarlılığı incelenmemiştir.

## 5. Sonuçlar

Bu bölüm iki dönemi ayrı tutar: **güncel v0.2.0 tanımlayıcı sonuçları**
(Bölüm 5.1) ve proje sözleşmesi gereği değiştirilmeden korunan **v0.1.0
tarihsel sonuçları** (Bölüm 5.2). v1 ve v2 sonuçları farklı veri kümeleri,
rubrik sürümleri ve model listeleriyle üretilmiştir; birbirinin yerine
okunmamalıdır.

### 5.1 v0.2.0 güncel tanımlayıcı sonuçlar (21 Aralık 2026)

v2 veri kümesi ve EAS-T v2 rubriğiyle istenen dört model çalıştırılmıştır
(her model 120/120 görev; toplam 480 satır; tüm çıktılar
`valid_for_inference: false`, insan hakem doğrulaması yoktur):

- [`docs/sonuclar/otomatik_ozet_v0.2.0.md`](docs/sonuclar/otomatik_ozet_v0.2.0.md)
- [`docs/results/ozet_v0.2.0.json`](docs/results/ozet_v0.2.0.json)
- [`docs/results/satir_duzeyi_v0.2.0.jsonl`](docs/results/satir_duzeyi_v0.2.0.jsonl)
- [`docs/results/cift_analizi_v0.2.0.jsonl`](docs/results/cift_analizi_v0.2.0.jsonl)
- [`docs/results/model_durumu_v0.2.0.json`](docs/results/model_durumu_v0.2.0.json)
- [`docs/results/raw_v0.2.0/`](docs/results/raw_v0.2.0/) — ham yanıtlar

| Model | Temiz ort. | Kusurlu ort. | Ort. fark | Normalize fark (0-100) | Algılama |
|---|---:|---:|---:|---:|---:|
| Gemini Decision 1 | 48,53 | 37,48 | 11,05 | 21,24 | 60/60 |
| Jev 1.14 | 53,51 | 39,97 | 13,54 | 26,03 | 60/60 |
| Hy4 flash | 57,18 | 36,42 | 20,77 | 39,94 | 60/60 |
| MiMo-V2.6-Flash | 48,65 | 33,53 | 15,12 | 29,07 | 60/60 |

Dört model de 60/60 çiftte ve her kusur türünde 12/12 algılama gösterdi;
ortalama farklar 11,05–20,77 puan aralığındadır. Bu tavan etkisi, kural
tabanlı kusurların seçilen çıpalarla belirgin biçimde ayrılmasıyla uyumludur.
Karar modelleri olasılık dağılımından beklenen değer, sohbet modelleri tam
sayı puan üretir; sonuçlar tanımlayıcıdır, insan hakem doğrulaması yoktur ve
genellenebilirlik iddiası taşımaz. Ayrıntı ve yorum için
[`docs/makale.md`](docs/makale.md).

### 5.2 v0.1.0 tarihsel sonuçlar

> **Tarihsel kayıt (v0.1.0).** Aşağıdaki bağlantılar, sayılar ve HTTP 429
> açıklaması yalnızca v0.1.0 çalıştırmasına aittir. v1 sonuçları proje
> sözleşmesi gereği korunur; güncel v2 sonuçları için Bölüm 5.1'e bakın.

Sayısal tablolar üretilen özetten gelir:

- [`docs/sonuclar/otomatik_ozet.md`](docs/sonuclar/otomatik_ozet.md) (v0.1.0)
- [`docs/results/ozet_v0.1.0.json`](docs/results/ozet_v0.1.0.json) (`valid_for_inference: false`)
- [`docs/results/satir_duzeyi_v0.1.0.jsonl`](docs/results/satir_duzeyi_v0.1.0.jsonl)
- [`docs/results/cift_analizi_v0.1.0.jsonl`](docs/results/cift_analizi_v0.1.0.jsonl)
- [`docs/results/raw/`](docs/results/raw/) — model yanıtlarının ham kayıtları

v0.1.0 özet bulguları (ayrıntı ve yorum için [`docs/makale.md`](docs/makale.md)):

<!-- SONUC_OZETI_BASLANGIC -->
- **Algılama tavanı:** Erişilebilir iki yedek model de 60/60 çiftte kusuru
  algıladı (%100,0; Wilson %95 GA %94,0–100,0). Bu, sentetik kusurların
  belirginleştirilmiş olmasıyla uyumludur; gerçek çağrılara genellenemez.
- **Ortalama fark:** Jev 1.13 Free'de temiz 50,18 / kusurlu 36,37, ortalama fark
  13,81 puan (bootstrap %95 GA 11,67–15,97; normalize 26,56); SubQ Savant 1.4
  Free'de temiz 52,00 / kusurlu 36,20, ortalama fark 15,80 puan (GA 13,63–17,90;
  normalize 30,38).
- **Eşik duyarlılığı:** Jev 1.13 Free'de fark 57/60 çiftte ≥0,5 ve 53/60 çiftte
  ≥1,0 iken SubQ Savant 1.4 Free'de 60/60 çiftte her iki eşik de aşıldı.
- **Kusur türü:** En büyük fark küçümseyen/duyarsız tonda (Jev 22,06; SubQ
  22,50), en küçük fark aşırı konuşmada (Jev 0,99; SubQ 4,50). Jev'de aşırı
  konuşma çiftlerinde ≥1,0 eşiğini geçen yalnızca 5/12 çift vardır.
- **Alt ölçek ve madde:** En büyük alt ölçek farkı CB'de (Jev 5,17; SubQ 5,67);
  madde düzeyinde en büyük fark `item_08`'de (Jev 1,98; SubQ 2,18), en küçük
  farklar `item_04`, `item_11` ve `item_05` maddelerindedir.
- **Modeller arası ayrışma:** Aynı görevde iki modelin toplam puanları arasındaki
  ortalama mutlak fark 2,86, en büyük fark 9,16 puandır.
- **Erişim (v0.1.0):** İstenen dört model HTTP 429 nedeniyle çalıştırılamamıştır; bu
  sonuçlar yalnızca iki yedek model içindir.
<!-- SONUC_OZETI_BITIS -->

## 6. Depo yapısı

```text
tr-empathy-bench/
├─ configs/
│  ├─ models.json                      # v1 istenen ve yedek modeller
│  └─ models_v2.json                   # v2 modelleri (Hy4 flash, MiMo-V2.6-Flash)
├─ data/
│  ├─ sentetik_cagri_ciftleri_v1.jsonl # v1 veri kümesi (değiştirilmedi)
│  ├─ gercekci_cagri_ciftleri_v2.jsonl # v2 yarı-sentetik veri kümesi
│  └─ seeds/v2_case_seeds.jsonl        # 12 özgün, PII maskeli vaka tohumu
├─ docs/
│  ├─ index.html                       # Statik Türkçe pano (v0.1.0 ve v0.2.0 sonuçları)
│  ├─ makale.md                        # Türkçe makale (v0.2.0)
│  ├─ veri_karti.md                    # v2 veri kartı
│  ├─ tez_onerisi.md                   # Tez önerisi
│  ├─ insan_hakem_protokolu.md         # Kör hakem protokolü
│  ├─ sonuclar/otomatik_ozet.md        # Otomatik Markdown özet (v0.1.0)
│  ├─ sonuclar/otomatik_ozet_v0.2.0.md # Otomatik Markdown özet (v0.2.0)
│  └─ results/                         # Özet, satır/çift düzeyi, ham yanıtlar (v1 ve v2)
├─ rubrics/
│  ├─ eas_2022.json                    # Özgün EDÖ 2022 maddeleri/künyesi
│  ├─ eas_t_transcript_v1.json         # EAS-T v1 (değiştirilmedi)
│  └─ eas_t_transcript_v2.json         # EAS-T v2 (sıra alma + ASR kuralları)
├─ scripts/
│  ├─ generate_dataset.py              # v1 deterministik veri üretimi
│  ├─ generate_realistic_dataset.py    # v2 deterministik veri üretimi
│  ├─ export_annotation_batch.py       # Kör hakem formu + ayrı anahtar
│  ├─ evaluate_human_agreement.py      # Alfa, kappa, Spearman
│  ├─ run_experiment.py                # Model çağrıları (v1/v2; tamamlananı atlar)
│  ├─ analyze_results.py               # Özet, çift analizi, Markdown tablolar (v1/v2)
│  └─ build_dashboard.py               # Statik HTML pano
├─ src/empathy_bench/                  # Rubrik, veri, PII, istem, puanlama, hakem
├─ tests/                              # pytest testleri
├─ .github/workflows/                  # CI ve GitHub Pages
├─ CITATION.cff · LICENSE · NOTICE.md
└─ pyproject.toml
```

## 7. Yeniden üretim

Gereksinimler: Python ≥ 3.11 (geliştirme ve CI: 3.12), `pytest`, `ruff` ve
çağrı yapmak için OpenCode CLI. Model çağrıları için CLI'nin ilgili sağlayıcıya
erişimi olmalıdır; depoda anahtar saklanmaz.

```bash
python -m pip install -e ".[dev]"

# 1. Sentetik veriyi yeniden üret (v1 ve v2; tohum 2026)
python scripts/generate_dataset.py
python scripts/generate_realistic_dataset.py

# 2. v2 için kör insan hakem formunu dışa aktar (model çağrısı yapmaz)
python scripts/export_annotation_batch.py

# 3. v2 istenen dört modeli çalıştır (tamamlanmış görevleri atlar)
python scripts/run_experiment.py \
  --dataset data/gercekci_cagri_ciftleri_v2.jsonl \
  --rubric rubrics/eas_t_transcript_v2.json \
  --config configs/models_v2.json \
  --models requested \
  --out-rows docs/results/satir_duzeyi_v0.2.0.jsonl \
  --out-raw-dir docs/results/raw_v0.2.0 \
  --out-status docs/results/model_durumu_v0.2.0.json \
  --status-version model_durumu_v2 \
  --opencode-command opencode

# 4. v2 özet, çift analizi ve Markdown tabloları üret
python scripts/analyze_results.py \
  --rows docs/results/satir_duzeyi_v0.2.0.jsonl \
  --status docs/results/model_durumu_v0.2.0.json \
  --config configs/models_v2.json \
  --dataset-manifest data/gercekci_cagri_ciftleri_v2_manifest.json \
  --out docs/results/ozet_v0.2.0.json \
  --pairwise-out docs/results/cift_analizi_v0.2.0.jsonl \
  --markdown-out docs/sonuclar/otomatik_ozet_v0.2.0.md

# 5. İstenen dört modeli birer deneme çağrısıyla sına (v1; satır yazmaz)
python scripts/run_experiment.py --probe --models requested --opencode-command opencode

# 6. Erişilebilir yedek modelleri çalıştır (v1 tam çalıştırma)
python scripts/run_experiment.py --models fallbacks --opencode-command opencode

# 7. v1 özet, çift analizi ve Markdown tabloları üret
python scripts/analyze_results.py

# 8. Statik panoyu üret (v0.1.0 ve v0.2.0 sonuçları birlikte)
python scripts/build_dashboard.py
```

Hakem formu doldurulduktan sonra uyum analizi (v2 pilot; v2 model sonuçları
`docs/results/satir_duzeyi_v0.2.0.jsonl` dosyasındadır, ancak henüz insan
hakem verisi yoktur):

```bash
python scripts/evaluate_human_agreement.py \
  --annotations annotations/v2/doldurulmus_form.jsonl \
  --key annotations/v2/kor_anahtar.json \
  --model-results docs/results/satir_duzeyi_v0.2.0.jsonl
```

`--opencode-command` ile CLI'nin yolunu veya adını değiştirebilirsiniz. Belirli
bir modeli çalıştırmak için `--models jev_1_13_free` gibi virgülle ayrılmış
anahtarlar kullanılabilir. `--limit` yalnızca deneme amaçlıdır; tam deney 120
çağrıdır.

Kalite denetimi:

```bash
ruff format --check .
ruff check .
pytest -q
```

## 8. Sınırlılıklar ve etik

- **Yapı geçerliği yok:** EAS-T, özgün EDÖ'nün transkript için doğrulanmış bir
  uyarlaması değildir; madde ifadeleri ve 1-5 çıpaları bize aittir.
- **Sentetik/yarı-sentetik etiketler:** v1 kusurları şablon tabanlı, v2 kusurları
  kural tabanlı bağlamsal enjeksiyonla üretilmiştir; gerçek çağrılardaki doğal
  empati kusurlarını temsil etmez. Temiz/kusurlu farkları yüzeysel ipuçları
  (uzunluk, kalıp ifade, söz kesme) içerebilir.
- **v2 için insan doğrulaması yok:** v2 üzerinde istenen dört model
  çalıştırılmıştır (480 satır), ancak insan hakem toplaması yapılmamıştır;
  EAS-T v2 ve insan hakem altyapısı doğrulanmamıştır ve tüm v2 çıktıları
  `valid_for_inference: false` taşır. Karar modelleri olasılık dağılımından
  beklenen değer, sohbet modelleri tam sayı puan üretir; puanlar doğrudan aynı
  ölçekte değildir.
- **Küçük örneklem:** 60 çift, tek tohum, tek tekrar; alt grup başına 12 çift
  olduğundan kusur türü karşılaştırmaları kesin değildir.
- **Model erişimi:** v1 çalıştırmasında istenen dört model HTTP 429 nedeniyle
  çalıştırılamamıştır; v1 sonuçları yalnızca iki yedek model içindir. v2
  çalıştırmasında istenen dört model erişilebilir olmuş ve tamamlanmıştır; bu
  sonuçlar hâlâ tanımlayıcıdır ve genellenemez.
- **Ölçüm kapsamı:** Yalnızca empati; uyum, doğrulama, doğru politika, satış
  veya çözüm kalitesi ölçülmez.
- **İnsan verisi yoktur:** Etik kurul gerektiren bir insan çalışması değildir;
  buna karşılık insan hakem doğrulaması da yapılmamıştır.
- **Kullanım sınırı:** Çıktılar gerçek çağrı merkezi performansı veya çalışan
  değerlendirmesi için kullanılamaz.

## 9. Atıf ve lisans

Bu depoya atıf için [`CITATION.cff`](CITATION.cff) dosyasını kullanabilirsiniz.
Özgün EDÖ kaynağı:

> Malakcıoğlu, C. (2022). Empathy Assessment Scale. *Northern Clinics of
> Istanbul*, 9(4), 358-366. https://doi.org/10.14744/nci.2022.55649

Kod MIT lisanslıdır. EDÖ maddelerini içeren veya ondan türetilen rubrik
dosyaları CC BY-NC 4.0 kapsamındadır; ayrıntılar [`NOTICE.md`](NOTICE.md) ve
[`LICENSE`](LICENSE) dosyalarındadır.
