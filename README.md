# tr-empathy-bench

**Türkçe çağrı transkriptlerinde yalnızca empati ölçümü için sentetik karşılaştırma
düzeneği ve EAS-T (EDÖ 2022 transkript uyarlaması) deneyi.**

- Statik pano: <https://alikula37.github.io/tr-empathy-bench/>
- Makale (Türkçe): [`docs/makale.md`](docs/makale.md)
- Veri kartı: [`docs/veri_karti.md`](docs/veri_karti.md)
- Otomatik özet: [`docs/sonuclar/otomatik_ozet.md`](docs/sonuclar/otomatik_ozet.md)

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
> 4. Veri kümesi tamamen **sentetiktir**; etiketler kontrollü kusur enjeksiyonuyla
>    üretilmiştir. İnsan hakem etiketi, gerçek çağrı verisi veya saha doğrulaması
>    yoktur.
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

## 3. Sentetik veri kümesi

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

## 4. Deney düzeneği

### 4.1 Modeller

`configs/models.json` istenen dört modeli ve erişilebilir yedekleri tanımlar.
İstemler ve çağrı yanıtları izlenebilirlik için OpenCode CLI
(`opencode api post ...`) üzerinden alınır; depoda kimlik bilgisi veya API
anahtarı tutulmaz.

| Yuva | İstenen model | API | Rol | Çalıştırma durumu |
|---|---|---|---|---|
| Karar 1 | Gemini Decision 1 (`opencode-go/gemini-decision-1`) | decisions | decision | `unavailable` — HTTP 429 kota/kullanım sınırı |
| Karar 2 | Jev 1.14 (`opencode-go/jev-1.14`) | decisions | decision | `unavailable` — HTTP 429 kota/kullanım sınırı |
| Ucuz sohbet 1 | GLM 5.3 Flash (`opencode-go/glm-5.3-flash`) | text | chat | `unavailable` — HTTP 429 kota/kullanım sınırı |
| Ucuz sohbet 2 | Qwen3.8 Flash (`opencode-go/qwen3.8-flash`) | text | chat | `unavailable` — HTTP 429 kota/kullanım sınırı |
| Yedek karar | Jev 1.13 Free (`opencode/jev-1.13-free`) | decisions | decision | Jev 1.14 yerine çalıştırıldı |
| Yedek sohbet | SubQ Savant 1.4 Free (`opencode-go/subq-savant-1.4-free`) | text | chat | İkinci ucuz sohbet modeli yerine çalıştırıldı |

İstenen dört model 18 Aralık 2026 tarihinde birer deneme çağrısıyla sınandı ve
sağlayıcı kota sınırı nedeniyle HTTP 429 döndürdü; bu durum
[`docs/results/model_durumu_v0.1.0.json`](docs/results/model_durumu_v0.1.0.json)
dosyasında kayıtlıdır. Bu nedenle **istenen dört modelli tam deney
tamamlanamamıştır**; raporlanan görgül sonuçlar yalnızca iki erişilebilir yedek
model içindir. Kota sıfırlandığında istenen modeller aynı betikle
çalıştırılabilir.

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
- **Çalıştırma notu:** Sohbet modelinin 120 görevi, gecikmeyi azaltmak için
  çift indeksine göre dört ayrık işçiye bölünmüş (her işçide 30 görev) ve her
  işçi kendi görevlerini en fazla 8'lik paketlerle puanlamıştır. Ham kayıtlar
  her paketin görev kimliklerini içerir. Betikle tekil çalıştırma aynı
  görevleri sıralı işler; paket bileşimi ham kayıttakinden farklı olabilir.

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

Sayısal tablolar üretilen özetten gelir:

- [`docs/sonuclar/otomatik_ozet.md`](docs/sonuclar/otomatik_ozet.md)
- [`docs/results/ozet_v0.1.0.json`](docs/results/ozet_v0.1.0.json) (`valid_for_inference: false`)
- [`docs/results/satir_duzeyi_v0.1.0.jsonl`](docs/results/satir_duzeyi_v0.1.0.jsonl)
- [`docs/results/cift_analizi_v0.1.0.jsonl`](docs/results/cift_analizi_v0.1.0.jsonl)
- [`docs/results/raw/`](docs/results/raw/) — model yanıtlarının ham kayıtları

Özet bulgular (ayrıntı ve yorum için [`docs/makale.md`](docs/makale.md)):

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
- **Erişim:** İstenen dört model HTTP 429 nedeniyle çalıştırılamamıştır; bu
  sonuçlar yalnızca iki yedek model içindir.
<!-- SONUC_OZETI_BITIS -->

## 6. Depo yapısı

```text
tr-empathy-bench/
├─ configs/models.json                 # İstenen ve yedek modeller
├─ data/                               # Sentetik veri kümesi + manifest
├─ docs/
│  ├─ index.html                       # Statik Türkçe pano (GitHub Pages)
│  ├─ makale.md                        # Türkçe makale
│  ├─ veri_karti.md                    # Veri kartı
│  ├─ sonuclar/otomatik_ozet.md        # Otomatik Markdown özet
│  └─ results/                         # Özet, satır/çift düzeyi, ham yanıtlar
├─ rubrics/
│  ├─ eas_2022.json                    # Özgün EDÖ 2022 maddeleri/künyesi
│  └─ eas_t_transcript_v1.json         # EAS-T transkript rubriği (doğrulanmamış)
├─ scripts/
│  ├─ generate_dataset.py              # Deterministik veri üretimi
│  ├─ run_experiment.py                # Model çağrıları, ham kayıt, satır kaydı
│  ├─ analyze_results.py               # Özet, çift analizi, Markdown tablolar
│  └─ build_dashboard.py               # Statik HTML pano
├─ src/empathy_bench/                  # Rubrik, veri, istem, istemci, puanlama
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

# 1. Sentetik veriyi yeniden üret (tohum 2026)
python scripts/generate_dataset.py

# 2. İstenen dört modeli birer deneme çağrısıyla sına (satır yazmaz)
python scripts/run_experiment.py --probe --models requested --opencode-command opencode

# 3. Erişilebilir yedek modelleri çalıştır (tam çalıştırma)
python scripts/run_experiment.py --models fallbacks --opencode-command opencode

# 4. Özet, çift analizi ve Markdown tabloları üret
python scripts/analyze_results.py

# 5. Statik panoyu üret
python scripts/build_dashboard.py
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
- **Sentetik etiketler:** Kusurlar kural tabanlı enjekte edilmiştir; gerçek
  çağrılardaki doğal empati kusurlarını temsil etmez. Temiz/teselli
  farkları yüzeysel ipuçları (uzunluk, kalıp ifade) içerebilir.
- **Küçük örneklem:** 60 çift, tek tohum, tek tekrar; alt grup başına 12 çift
  olduğundan kusur türü karşılaştırmaları kesin değildir.
- **Model erişimi:** İstenen dört model HTTP 429 nedeniyle çalıştırılamamıştır;
  yedek modeller asıl modellerin birebir muadili değildir. Sonuçlar yalnızca
  çalıştırılan iki yedek model içindir.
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
