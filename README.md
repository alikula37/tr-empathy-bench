# tr-empathy-bench

**Türkçe çağrı transkriptlerinde yalnızca empatiyi ölçmeye odaklanan açık bir
deney düzeneği: puanlama cetveli (rubrik), kurgusal konuşma diline yakın deneme
verisi, model sonuçları ve kör insan hakem kurulumu.**

Bu depo şu soruya yanıt arar: Aynı müşteri görüşmesinin temiz hâli ile yalnızca
empatiyle ilgili bir kusur eklenmiş hâli yan yana konduğunda, farklı dil
modelleri bu iki çağrıya farklı empati puanı veriyor mu? Amaç gerçek çağrıları
veya çalışanları yargılamak değil; empatiyi diğer ölçütlerden ayırıp
ölçülebilir ve denetlenebilir bir karşılaştırma kurmaktır. Depoda bunun için
kullanılan puanlama cetveli, açık veri üretim betikleri, model yanıtları, özet
tablolar ve insan hakem formu birlikte yer alır.

**Güncel çalışma (Aralık 2026) — kısa özet.** Dört dil modeli, 60 temiz/empati
kusurlu çiftte (120 çağrı) çalıştırıldı. Dört model de her bir empati kusuru
türünde 12/12 çiftte temiz sürüme kusurlu sürümden daha yüksek puan verdi
(toplamda her model 60/60 çift); temiz ve kusurlu çağrılar arasındaki ortalama
puan farkı 13-65 ölçeğinde 11,05–20,77 puan aralığındaydı. Buradaki “60/60”
bir doğruluk veya başarı oranı değildir; yalnızca kural gereği eklenen
kusurların bu cetvelde temiz sürüme göre daha düşük puan almasıdır ve eklenen
kusurlar belirgin olduğu için tavan etkisi beklenir. Sonuçlar yalnızca bu
kurgusal deneme verisini ve bu çalışmada yazılan puanlama cetvelini anlatır;
gerçek çağrı performansı değildir ve insan hakem doğrulaması yapılmamıştır.

**Önce birkaç terim:**

- **Kurgusal / yarı-sentetik veri:** Bu depodaki çağrılar gerçek kayıtlardan
  alınmamıştır; tamamen kurgudur. 12 şikâyet başlığı, gerçek müşteri
  şikâyetlerinde sık görülen konulardan esinlenilerek bu proje için yazılmış
  özgün vaka tohumlarıdır. Kişiler, tutarlar ve olaylar hayal ürünüdür; ad,
  telefon ve tutar alanlarında `[MÜŞTERİ_ADI]`, `[TELEFON]` gibi yer tutucular
  kullanılır. Veri, kural tabanlı ASR/diyalog gürültüsüyle üretilmiş
  yarı-sentetik/kurgusal bir derlemdir; gerçek kişisel veri, gerçek çağrı,
  müşteri, şirket veya üçüncü taraf verisi içermez.
- **Rubrik (puanlama cetveli):** Her madde için 1 ile 5 arasında ne zaman hangi
  puanın verileceğini davranış örnekleriyle tanımlayan cetveldir. Buradaki
  EAS-T v2, 13 maddelik bir empati ölçeğinin (EDÖ 2022; bireylerin kendi
  eğilimlerini bildirdiği bir öz-bildirim ölçeği) çağrı transkriptleri için bu
  çalışmada uyarlanmış hâlidir; ayrıntılı bilimsel geçerlik çalışması yoktur.
- **Empati kusuru:** Bir çağrıda empatiyi zayıflatan, kuralla eklenmiş
  davranıştır (ör. duygusal anda yalnızca prosedür okumak, küçümseyen ton, içi
  boş teselli, erken kapatma, söz kesip uzun monolog kurma).
- **İnsan hakem doğrulaması:** Bağımsız insan değerlendiricilerin aynı
  transkriptleri puanlayıp birbirleriyle ve model puanlarıyla ne kadar
  uyuştuğunun ölçülmesidir. Bu depoda bunun için kör form ve analiz betikleri
  hazırdır, ancak henüz hakem verisi toplanmamıştır.

- Statik pano: <https://alikula37.github.io/tr-empathy-bench/>
- Makale (Türkçe): [`docs/makale.md`](docs/makale.md)
- Veri kartı: [`docs/veri_karti.md`](docs/veri_karti.md)
- İnsan hakem protokolü: [`docs/insan_hakem_protokolu.md`](docs/insan_hakem_protokolu.md)
- Otomatik özet — Güncel çalışma (Aralık 2026): [`docs/sonuclar/otomatik_ozet_v0.2.0.md`](docs/sonuclar/otomatik_ozet_v0.2.0.md)
- Tez önerisi: [`docs/tez_onerisi.md`](docs/tez_onerisi.md)

> **Güncel çalışma notu (Aralık 2026).** Çalışma, 12 kurgusal vaka tohumundan
> kural tabanlı ASR (konuşmayı metne dönüştürme) ve diyalog gürültüsüyle
> üretilmiş yarı-sentetik/kurgusal veri kümesini (60 çift / 120 görüşme, tohum
> 2026), sıra alma ve konuşma tanıma gürültüsüne toleranslı EAS-T puanlama
> cetvelini, kör insan uzman değerlendirme formu ve uyum analizi altyapısını ve
> dört dil modelinin çalıştırmasını (her model 120/120 görev; toplam 480 satır)
> kapsar. Sonuçlar yalnızca bu kurgusal veri kümesini betimler; insan hakem
> doğrulaması yoktur ve akademik çıkarım için doğrulanmamıştır.

> **Önemli uyarı**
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
> 4. Güncel **yarı-sentetik/kurgusal** veri kümesi, gerçek müşteri şikayeti
>    senaryolarından soyutlanarak oluşturulmuş özgün vaka tohumları ve kural
>    tabanlı ASR/diyalog gürültüsüyle üretilmiştir. Veri tamamen kurgudur;
>    kişiler, tutarlar ve olaylar hayal ürünüdür, ad/telefon/tutar alanlarında
>    yer tutucular kullanılır. Gerçek kişisel veri, gerçek çağrı verisi, insan
>    hakem etiketi veya saha doğrulaması yoktur; `pii_masker` aracı ayrıca
>    test edilmiş bir güvenlik önlemidir, bu veri kümesinde maskelenecek gerçek
>    kişisel veri yoktur.
> 5. Sonuçlar gerçek çağrı merkezi performansı, model sıralaması veya
>    genellenebilirlik iddiası olarak yorumlanamaz.

## 1. Araştırma sorusu

Aynı kurgusal senaryonun temiz ve yalnızca empatiyle ilgili bir kusur eklenmiş
sürümü karşılaştırıldığında, farklı türdeki dil modelleri EAS-T toplam puanında
bir fark üretiyor mu? Üretilen fark kusur türüne ve alt ölçeklere göre nasıl
değişiyor?

## 2. Ölçüm: EDÖ 2022 ve EAS-T v2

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

### 2.2 EAS-T v2 transkript uyarlaması

`rubrics/eas_t_transcript_v2.json`, her EDÖ maddesini çağrı transkriptinde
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

v2 rubriği iki ek kural getirir:

- **Sıra alma:** SI ve CB maddelerinin 1-5 çıpaları söz kesme, konuşma alanı
  bırakmama ve uzun monolog kurmayı açıkça cezalandırır. Müşterinin sözünü kesme
  veya görüşmeyi domine eden monolog varsa ilgili maddelerde en fazla 2 puan
  verilir; 4-5 puan için müşteriye konuşma alanı bırakma ve aktif dinleme kanıtı
  aranır.
- **ASR toleransı:** Transkript otomatik konuşma tanıma çıktısı olabilir; imla,
  noktalama, büyük/küçük harf, dolgu sözcükleri ve küçük sözcük sırası hataları
  empati puanını düşürmemelidir. Bu kural rubrik yönergesine ve sistem istemine
  (`src/empathy_bench/prompt.py`) eklenmiştir.

> EAS-T bu depo kapsamında geliştirilmiş deneysel bir uyarlamadır. Geçerlik,
> güvenirlik, uzman içerik geçerliği veya insan hakem uyumu çalışması
> yapılmamıştır. Özgün EDÖ'nün transkriptler için geçerli olduğu iddia edilemez.

## 3. Veri kümesi: yarı-sentetik/kurgusal v2

`data/gercekci_cagri_ciftleri_v2.jsonl` — **60 çift / 120 çağrı**, tohum 2026,
`valid_for_inference: false`, `human_validation: false`.

Veri tamamen kurgudur: 12 şikâyet başlığı, gerçek müşteri şikâyetlerinde sık
görülen konulardan esinlenilerek/soyutlanarak bu proje için yazılmış özgün vaka
tohumlarıdır (`data/seeds/v2_case_seeds.jsonl`). Kişiler, tutarlar ve olaylar
hayal ürünüdür; ad, telefon, tutar gibi alanlarda `[MÜŞTERİ_ADI]`, `[TELEFON]`,
`[TUTAR]` gibi yer tutucular kullanılır. `pii_masker` aracı ayrıca test edilmiş
bir güvenlik önlemidir; bu veri kümesinde maskelenecek gerçek kişisel veri
yoktur. Hiçbir gerçek çağrı, müşteri, şirket veya üçüncü taraf verisi
kullanılmaz; tüm üretim deterministik ve yereldir.

| Boyut | Tasarım |
|---|---|
| Vaka tohumları (12) | faturalama, teknik destek, satış, teslimat, abonelik, ödeme, satış sonrası, kamu hizmeti, rezervasyon, sigorta, iletişim alanlarından özgün, kurgusal senaryolar (`seed_01` … `seed_12`) |
| Diyalog yapısı | 8-12 tur; her turda `[dd:ss]` zaman damgası, `MÜŞTERİ`/`TEMSİLCİ` etiketi, kimlik doğrulama akışı |
| Empati kusurları (5) | bağlama uygun, gri alan kusur enjeksiyonu: prosedür okuma, kibar görünen küçümseyici ton, somut adım yerine genel teselli, erken kapatma, söz kesme + monolog |
| ASR/diyalog gürültüsü | dolgu sözcükleri, noktalama eksiltme, harf düşürme, sözcük tekrarı, kesik cümleler |
| Yer tutucular | deterministik `pii_masker` ile `[MÜŞTERİ_ADI]`, `[TCKN]`, `[TELEFON]`, `[TUTAR]`, `[IBAN]`, `[E_POSTA]`, `[SON_DORT_HANE]`; gerçek kişisel veri yoktur |
| Kontrol | Aynı vaka tohumunun temiz çağrısı beş çiftte birebir aynıdır; çift içi fark yalnızca hedeflenen kusurdan kaynaklanır |

v2 veri kümesi `scripts/generate_realistic_dataset.py` ile deterministik olarak
yeniden üretilir; ayrıntılar [`docs/veri_karti.md`](docs/veri_karti.md) ve
`data/gercekci_cagri_ciftleri_v2_manifest.json` dosyalarındadır. v2 üzerinde
dört dil modeli 21 Aralık 2026'da çalıştırılmıştır (480 satır); sonuçlar
`docs/results/satir_duzeyi_v0.2.0.jsonl`, `docs/results/ozet_v0.2.0.json` ve
ham yanıtlar `docs/results/raw_v0.2.0/` altındadır.

### 3.1 İnsan hakem altyapısı

`scripts/export_annotation_batch.py`, v2 verisinden tabakalı ve kör bir örneklem
seçer (varsayılan 40 çağrı: 20 temiz, 20 kusurlu; her kusur türünden 4 çağrı).
Formda `pair_id`, `condition`, `defect`, `scenario` veya model puanı bulunmaz;
eşleme ayrı `kor_anahtar.json` dosyasında tutulur. `scripts/evaluate_human_agreement.py`
sıralı Krippendorff alfası, Cohen kappası (çok hakemli durumda çift ortalaması)
ve isteğe bağlı model–hakem Spearman korelasyonunu hesaplar. Ön eşikler alfa ≥
0,67, kappa ≥ 0,60, rho ≥ 0,70'tir; bu eşikler `valid_for_inference: false`
bayrağını otomatik olarak kaldırmaz. Henüz hakem verisi yoktur; protokol
[`docs/insan_hakem_protokolu.md`](docs/insan_hakem_protokolu.md) dosyasındadır.

## 4. Deney düzeneği

### 4.1 Modeller

İstemler ve çağrı yanıtları izlenebilirlik için OpenCode CLI
(`opencode api post ...`) üzerinden alınır; depoda kimlik bilgisi veya API
anahtarı tutulmaz.

Model listesi [`configs/models_v2.json`](configs/models_v2.json) dosyasındadır.
Dört dil modelinin tamamı 21 Aralık 2026'da v2 veri kümesi ve EAS-T v2
rubriğiyle çalıştırılmış, 4/4 model 120/120 görevi tamamlamıştır (toplam 480
satır). Tüm v2 çıktıları `valid_for_inference: false` taşır ve insan hakem
doğrulaması yoktur. Durum kaydı:
[`docs/results/model_durumu_v0.2.0.json`](docs/results/model_durumu_v0.2.0.json).

| Yuva | Model | API | Rol | Çalıştırma durumu |
|---|---|---|---|---|
| Karar 1 | Gemini Decision 1 (`opencode-go/gemini-decision-1`) | decisions | decision | `completed` — 120/120 |
| Karar 2 | Jev 1.14 (`opencode-go/jev-1.14`) | decisions | decision | `completed` — 120/120 |
| Sohbet 1 | Hy4 flash (`opencode-go/hy4-flash`) | text | chat | `completed` — 120/120 |
| Sohbet 2 | MiMo-V2.6-Flash (`opencode-go/mimo-v2.6-flash`) | text | chat | `completed` — 120/120 |

Sonuçlar ayrı dosyalarda tutulur:
[`docs/results/satir_duzeyi_v0.2.0.jsonl`](docs/results/satir_duzeyi_v0.2.0.jsonl),
[`docs/results/model_durumu_v0.2.0.json`](docs/results/model_durumu_v0.2.0.json),
[`docs/results/ozet_v0.2.0.json`](docs/results/ozet_v0.2.0.json),
[`docs/results/cift_analizi_v0.2.0.jsonl`](docs/results/cift_analizi_v0.2.0.jsonl)
ve `docs/results/raw_v0.2.0/`.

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
- **Çalıştırma notu:** v2 çalıştırması sıralı ve 8'lik paketlerle yapılmıştır;
  `run_experiment.py` daha önce tamamlanmış görevleri atlayarak kesintiden sonra
  devam edebilir.

### 4.3 Analiz

- Puan ayrımı kuralı: aynı çiftte `EAS-T_toplam(clean) > EAS-T_toplam(defect)`
  ise temiz sürüme daha yüksek puan verilmiş sayılır (`fark > 0`). Bu bir
  doğruluk veya başarı oranı değildir; yalnızca yön farkıdır. Duyarlılık için
  `fark >= 0.5` ve `fark >= 1.0` eşikleri de raporlanır.
- Oranlar için Wilson %95 güven aralığı; ortalama farklar için 2000 tekrarlı
  bootstrap %95 güven aralığı (tohum 2026).
- Sonuçlar kusur türü, alt ölçek ve 13 madde düzeyinde özetlenir.
- Her çağrı tek tekrarda (`repeat=0`) çalıştırılmıştır; örnekleme varyansı veya
  sıcaklık duyarlılığı incelenmemiştir.

## 5. Sonuçlar (güncel çalışma)

v2 veri kümesi ve EAS-T v2 rubriğiyle dört dil modeli çalıştırılmıştır (her
model 120/120 görev; toplam 480 satır; tüm çıktılar `valid_for_inference: false`,
insan hakem doğrulaması yoktur):

- [`docs/sonuclar/otomatik_ozet_v0.2.0.md`](docs/sonuclar/otomatik_ozet_v0.2.0.md)
- [`docs/results/ozet_v0.2.0.json`](docs/results/ozet_v0.2.0.json)
- [`docs/results/satir_duzeyi_v0.2.0.jsonl`](docs/results/satir_duzeyi_v0.2.0.jsonl)
- [`docs/results/cift_analizi_v0.2.0.jsonl`](docs/results/cift_analizi_v0.2.0.jsonl)
- [`docs/results/model_durumu_v0.2.0.json`](docs/results/model_durumu_v0.2.0.json)
- [`docs/results/raw_v0.2.0/`](docs/results/raw_v0.2.0/) — ham yanıtlar

| Model | Temiz ort. | Kusurlu ort. | Ort. fark | Normalize fark (0-100) | Temiz sürüme daha yüksek puan |
|---|---:|---:|---:|---:|---:|
| Gemini Decision 1 | 48,53 | 37,48 | 11,05 | 21,24 | 60/60 |
| Jev 1.14 | 53,51 | 39,97 | 13,54 | 26,03 | 60/60 |
| Hy4 flash | 57,18 | 36,42 | 20,77 | 39,94 | 60/60 |
| MiMo-V2.6-Flash | 48,65 | 33,53 | 15,12 | 29,07 | 60/60 |

Dört model de 60/60 çiftte temiz sürüme kusurlu sürümden daha yüksek puan
verdi ve her kusur türünde 12/12 çiftte aynı yönde puan ayrımı gösterdi;
ortalama farklar 11,05–20,77 puan aralığındadır. Buradaki “60/60” bir
doğruluk/başarı oranı değildir; kural gereği eklenen kusurlar seçilen çıpalarla
belirgin biçimde ayrıldığı için tavan etkisi beklenir ve gözlenmiştir. Karar
modelleri olasılık dağılımından beklenen değer, sohbet modelleri tam sayı puan
üretir; sonuçlar tanımlayıcıdır, insan hakem doğrulaması yoktur ve
genellenebilirlik iddiası taşımaz. Ayrıntı ve yorum için
[`docs/makale.md`](docs/makale.md).

## 6. Depo yapısı

```text
tr-empathy-bench/
├─ configs/
│  ├─ models.json                      # arşiv: eski pilot model listesi
│  └─ models_v2.json                   # güncel model listesi (dört dil modeli)
├─ data/
│  ├─ sentetik_cagri_ciftleri_v1.jsonl # arşiv: eski pilot veri kümesi
│  ├─ gercekci_cagri_ciftleri_v2.jsonl # güncel yarı-sentetik/kurgusal veri kümesi
│  └─ seeds/v2_case_seeds.jsonl        # 12 özgün, kurgusal vaka tohumu
├─ docs/
│  ├─ index.html                       # Statik Türkçe pano
│  ├─ makale.md                        # Türkçe makale
│  ├─ veri_karti.md                    # güncel veri kartı
│  ├─ tez_onerisi.md                   # Tez önerisi
│  ├─ insan_hakem_protokolu.md         # Kör hakem protokolü
│  ├─ sonuclar/otomatik_ozet.md        # arşiv: eski pilot Markdown özeti
│  ├─ sonuclar/otomatik_ozet_v0.2.0.md # güncel otomatik Markdown özet
│  └─ results/                         # Güncel özet, satır/çift düzeyi, ham yanıtlar
├─ rubrics/
│  ├─ eas_2022.json                    # Özgün EDÖ 2022 maddeleri/künyesi
│  ├─ eas_t_transcript_v1.json         # arşiv: eski EAS-T v1 rubriği
│  └─ eas_t_transcript_v2.json         # güncel EAS-T v2 (sıra alma + ASR kuralları)
├─ scripts/
│  ├─ generate_dataset.py              # arşiv v1 veri üretimi
│  ├─ generate_realistic_dataset.py    # v2 deterministik veri üretimi
│  ├─ export_annotation_batch.py       # Kör hakem formu + ayrı anahtar
│  ├─ evaluate_human_agreement.py      # Alfa, kappa, Spearman
│  ├─ run_experiment.py                # Model çağrıları (tamamlananı atlar)
│  ├─ analyze_results.py               # Özet, çift analizi, Markdown tablolar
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

# 1. v2 veri kümesini yeniden üret (tohum 2026)
python scripts/generate_realistic_dataset.py

# 2. Kör insan hakem formunu dışa aktar (model çağrısı yapmaz)
python scripts/export_annotation_batch.py

# 3. Dört dil modelini çalıştır (tamamlanmış görevleri atlar)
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

# 4. Özet, çift analizi ve Markdown tabloları üret
python scripts/analyze_results.py \
  --rows docs/results/satir_duzeyi_v0.2.0.jsonl \
  --status docs/results/model_durumu_v0.2.0.json \
  --config configs/models_v2.json \
  --dataset-manifest data/gercekci_cagri_ciftleri_v2_manifest.json \
  --out docs/results/ozet_v0.2.0.json \
  --pairwise-out docs/results/cift_analizi_v0.2.0.jsonl \
  --markdown-out docs/sonuclar/otomatik_ozet_v0.2.0.md

# 5. Statik panoyu üret
python scripts/build_dashboard.py
```

Hakem formu doldurulduktan sonra uyum analizi (henüz insan hakem verisi yoktur):

```bash
python scripts/evaluate_human_agreement.py \
  --annotations annotations/v2/doldurulmus_form.jsonl \
  --key annotations/v2/kor_anahtar.json \
  --model-results docs/results/satir_duzeyi_v0.2.0.jsonl
```

`--opencode-command` ile CLI'nin yolunu veya adını değiştirebilirsiniz. Belirli
bir modeli çalıştırmak için `--models gemini_decision_1` gibi virgülle ayrılmış
anahtarlar kullanılabilir. `--limit` yalnızca deneme amaçlıdır; tam deney 120
çağrıdır.

Kalite denetimi:

```bash
ruff format --check .
ruff check .
pytest -q
```

## 8. Sınırlılıklar ve etik

- **Yapı geçerliği yok:** EAS-T v2, özgün EDÖ'nün transkript için doğrulanmış
  bir uyarlaması değildir; madde ifadeleri ve 1-5 çıpaları bize aittir.
- **Kurgusal/yarı-sentetik etiketler:** Kusurlar kural tabanlı bağlamsal
  enjeksiyonla üretilmiştir; gerçek çağrılardaki doğal empati kusurlarını temsil
  etmez. Temiz/kusurlu farkları yüzeysel ipuçları (uzunluk, kalıp ifade, söz
  kesme) içerebilir; bu nedenle 60/60 puan ayrımı bir doğruluk/başarı oranı
  değildir ve tavan etkisi barındırır.
- **İnsan doğrulaması yok:** Dört dil modeli çalıştırılmıştır (480 satır), ancak
  insan hakem toplaması yapılmamıştır; EAS-T v2 ve insan hakem altyapısı
  doğrulanmamıştır ve tüm çıktılar `valid_for_inference: false` taşır. Karar
  modelleri olasılık dağılımından beklenen değer, sohbet modelleri tam sayı puan
  üretir; puanlar doğrudan aynı ölçekte değildir.
- **Küçük örneklem:** 60 çift, tek tohum, tek tekrar; alt grup başına 12 çift
  olduğundan kusur türü karşılaştırmaları kesin değildir.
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

## Arşiv: önceki pilot çalışma (v0.1.0)

Önceki pilot çalışma, 12 şablon senaryo ve 5 kusur türünden oluşan 60 sentetik
çift (120 çağrı) üzerinde yalnızca iki erişilebilir yedek modelle (Jev 1.13
Free, SubQ Savant 1.4 Free) 240 satır üretmiştir; istenen dört model o dönemde
sağlayıcı kota sınırı nedeniyle HTTP 429 döndüğü için çalıştırılamamıştır.
Tarihsel kayıtlar değiştirilmeden korunur; güncel bulgularla karıştırılmamalıdır:

- [`docs/sonuclar/otomatik_ozet.md`](docs/sonuclar/otomatik_ozet.md)
- [`docs/results/ozet_v0.1.0.json`](docs/results/ozet_v0.1.0.json)
- [`docs/results/satir_duzeyi_v0.1.0.jsonl`](docs/results/satir_duzeyi_v0.1.0.jsonl)
- [`docs/results/cift_analizi_v0.1.0.jsonl`](docs/results/cift_analizi_v0.1.0.jsonl)
- [`docs/results/model_durumu_v0.1.0.json`](docs/results/model_durumu_v0.1.0.json)
- [`docs/results/raw/`](docs/results/raw/) — eski model yanıtlarının ham kayıtları
