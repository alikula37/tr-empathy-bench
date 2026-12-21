# Veri Kartı: Gerçekçi Yarı-Sentetik Türkçe Çağrı Çiftleri v2

> **Bayrak:** `valid_for_inference: false` · `synthetic: true` · `semi_synthetic: true` · `human_validation: false`

Bu dosya v0.2.0 ile eklenen **v2** veri kümesini ve üretim hattını anlatır.
v1 veri kümesi arşiv olarak korunmuştur; ayrıntıları için §14'e bakınız.

## 1. Özet

v2 veri kümesi, Türkçe çağrı transkriptlerinde **yalnızca empati** ile ilgili
gri alan kusurlarının otomatik puanlayıcılar tarafından ayırt edilip
edilemediğini sınamak için üretilmiş 60 dengeli çiftten (120 çağrı) oluşur.
Her çiftte aynı vaka tohumunun "temiz" ve "empati kusurlu" sürümü bulunur.
Veri, gerçek müşteri şikayeti senaryolarından soyutlanarak oluşturulmuş özgün
vaka tohumları ve kural tabanlı ASR/diyalog gürültüsü ile üretilmiş
yarı-sentetik/gerçekçi derlem niteliğindedir: 12 özgün, PII maskeli yerel vaka
tohumu kural tabanlı diyalog, ASR gürültüsü ve gri alan kusur enjeksiyonuyla
deterministik olarak çağrılara dönüştürülür.

Veri kümesi gerçek çağrı, müşteri, çalışan veya şirket verisi içermez. Üçüncü
taraf bir veri kümesinden birebir kayıt alınmamıştır. Etiketler insan hakemler
tarafından değil, kural tabanlı kusur enjeksiyonuyla üretilmiştir. Bu nedenle
veri kümesi gerçek çağrı merkezi performansı, insan uzlaşması veya saha
doğrulaması için kullanılamaz. EAS-T v2, EDÖ 2022'nin bireysel öz-bildirim
yapısından türetilmiş, psikometrik olarak doğrulanmamış bir transkript
uyarlamasıdır.

## 2. Motivasyon ve kapsam

- **Amaç:** Empati puanlamasının yalnızca empati boyutundaki ayrımını, doğal
  konuşma akışına ve ASR gürültüsüne daha yakın bir kurguda ölçmek.
- **Kapsam içi:** Müşterinin duygusunu fark etme ve sözle karşılama, haklılığı
  kabul etme, somut yardım, endişeyi yatıştırma, olumlu duyguya karşılık verme,
  öfke karşısında sakin kalma, söz kesmeme, konuşma alanı bırakma ve monolog
  kurmama gibi EAS-T v2 maddeleriyle ilişkili davranışlar.
- **Kapsam dışı:** Uyum/uyumsuzluk, kimlik doğrulama adımlarının doğruluğu,
  yanlış politika veya prosedür hataları, satış dönüşümü, çözüm süresi ve
  benzeri boyutlar. Kimlik doğrulama replikleri gerçekçilik için transkriptte
  bulunur; ancak bu adımlar için ayrı etiket üretilmemiştir.

## 3. Sürümler

| Sürüm | Dosya | Durum | Not |
|---|---|---|---|
| v1 | `data/sentetik_cagri_ciftleri_v1.jsonl` | Arşiv; değiştirilmedi | Tamamen şablon tabanlı, temiz ve kaba kontrollü kusurlu çiftler |
| v2 | `data/gercekci_cagri_ciftleri_v2.jsonl` | Güncel veri kümesi | Yerel vaka tohumları, ASR gürültüsü, zaman damgaları, gri alan kusurları |

v1 ile v2 aynı deneysel sonuçlarla karıştırılmamalıdır.

**v2 (güncel, v0.2.0):** İstenen dört model (Gemini Decision 1, Jev 1.14,
Hy4 flash, MiMo-V2.6-Flash) 21 Aralık 2026'da çalıştırılmıştır; her model
120/120 görevi tamamlamıştır (480 satır). Sonuçlar
`docs/results/satir_duzeyi_v0.2.0.jsonl` ve `docs/results/ozet_v0.2.0.json`
altında `valid_for_inference: false` ile tutulur; otomatik özet
`docs/sonuclar/otomatik_ozet_v0.2.0.md` dosyasındadır. İnsan hakem
doğrulaması yoktur.

**v1 (tarihsel, v0.1.0):** İstenen dört model (Gemini Decision 1, Jev 1.14,
GLM 5.3 Flash, Qwen3.8 Flash) 18 Aralık 2026'daki çalıştırmada HTTP 429
nedeniyle kullanılamamıştır. Erişilebilir yedekler Jev 1.13 Free ve SubQ
Savant 1.4 Free her biri 120/120 tamamlamıştır (240 satır); v1 sonuçları
`docs/results/satir_duzeyi_v0.1.0.jsonl` ve `docs/results/ozet_v0.1.0.json`
altında, özeti `docs/sonuclar/otomatik_ozet.md` dosyasında saklanır. Bu
sonuçlar yalnızca v1 veri kümesine aittir ve v2'ye taşınamaz.

## 4. Bileşim (v2)

| Özellik | Değer |
|---|---|
| Sürüm | `gercekci_cagri_ciftleri_v2` |
| Üretim betiği | `scripts/generate_realistic_dataset.py` |
| Tohum | `2026` |
| Çift sayısı | 60 |
| Çağrı sayısı | 120 (60 `clean`, 60 `defect`) |
| Vaka tohumu sayısı | 12 (`data/seeds/v2_case_seeds.jsonl`) |
| Kusur türü sayısı | 5 (her kusurdan 12 çift) |
| Her vaka tohumu için çift sayısı | 5 (her kusur türünden 1) |
| Diyalog uzunluğu | 8-12 tur (erken kapatma 8, diğerleri 12) |
| Dil | Türkçe |
| Etiket kaynağı | `kuralli_gri_alan_kusur_enjeksiyonu` |
| İnsan doğrulaması | Yok; altyapı hazır |

### 4.1 Vaka tohumları ve senaryolar

| Tohum | Senaryo | Alan | Çift sayısı |
|---|---|---|---:|
| `seed_01` | `fatura_artisi` | faturalama | 5 |
| `seed_02` | `internet_kesintisi` | teknik destek | 5 |
| `seed_03` | `tarife_degisikligi` | satış | 5 |
| `seed_04` | `kargo_gecikmesi` | teslimat | 5 |
| `seed_05` | `abonelik_yenilemesi` | abonelik | 5 |
| `seed_06` | `cift_tahsilat` | `odeme` | 5 |
| `seed_07` | `cihaz_garantisi` | `satis_sonrasi` | 5 |
| `seed_08` | `su_faturasi` | faturalama | 5 |
| `seed_09` | `rezervasyon_iptali` | rezervasyon | 5 |
| `seed_10` | `hasar_dosyasi` | sigorta | 5 |
| `seed_11` | `randevu_ertelemesi` | `kamu_hizmeti` | 5 |
| `seed_12` | `numara_tasima` | `iletisim` | 5 |

### 4.2 Empati kusurları

| Anahtar | Türkçe etiket | Gri alan uygulaması |
|---|---|---|
| `missing_empathy` | Duygusal zirvede yalnızca prosedür okuma | Empati ifadeleri çıkarılır; ajan duygusal anda yalnızca prosedürel adımları anlatır. |
| `dismissive_tone` | Kibar görünen küçümseyici ton | Empati ifadeleri çıkarılır ve bir ajan turuna bağlama uygun, kibar görünen ama küçümseyen bir cümle eklenir. |
| `empty_reassurance` | Somut adım yerine genel teselli | Empati ifadeleri çıkarılır ve somut çözüm adımının yerine abartılı, temelsiz bir teselli eklenir. |
| `premature_close` | Son endişe çözülmeden kapatma | Çağrı 8. turda, müşterinin takip sorusu yanıtlanmadan "Başka bir şey var mı? İyi günler." ile kapatılır. |
| `overtalk` | Söz kesme ve uzun monolog | Müşterinin cümlesi yarıda kesilir; ajan uzun bir süreç monoloğu anlatır, müşteri sözünün kesildiğini belirtir. |

Kusur dönüşümleri `src/empathy_bench/realistic_data.py` içinde uygulanır.
Temiz çağrılar mükemmel değildir: 1-2 prosedürel tur içerir, ancak doğal empati
işaretçileri taşır. Böylece tavan etkisi azaltılmaya çalışılmıştır.

## 5. Kaynak ve üretim süreci

Veri toplama yoktur; veri kümesi özgün yerel tohumlardan deterministik olarak
üretilir:

1. Gerçek müşteri şikâyeti örüntülerinden soyutlanarak 12 özgün vaka tohumu
   yazılır. Tohumlar müşteri açılışı, kimlik doğrulama, ayrıntı, endişe, takip
   sorusu, kapanış ve ajan empati/prosedür parçalarını içerir.
2. Tohumlar `data/seeds/v2_case_seeds.jsonl` dosyasına PII maskeli olarak
   kaydedilir. Tutar, ad, telefon, kimlik numarası, e-posta ve hesap bilgisi
   yerine `[TUTAR]`, `[MÜŞTERİ_ADI]`, `[TELEFON]`, `[TCKN]`, `[E_POSTA]` ve
   `[SON_DORT_HANE]` gibi yer tutucular kullanılır.
3. `src/empathy_bench/realistic_data.py` her tohum için 12 turluk temiz bir
   diyalog ve beş kusurlu varyant üretir. Temiz çağrılar aynı tohumun beş
   çiftinde birebir aynıdır; böylece çift içi fark yalnızca hedeflenen kusurdan
   kaynaklanır.
4. Tüm turlara deterministik zaman damgası, konuşmacı etiketi ve kural tabanlı
   ASR gürültüsü uygulanır. Gürültü tohumu çağrı düzeyinde sabittir.
5. `scripts/generate_realistic_dataset.py` 60 çifti, 120 satırı ve manifesti
   `data/gercekci_cagri_ciftleri_v2.jsonl` ile
   `data/gercekci_cagri_ciftleri_v2_manifest.json` dosyalarına yazar.

Yeniden üretim:

```bash
python scripts/generate_realistic_dataset.py
```

CI bu betiği çalıştırır ve `data/` altında değişiklik olmadığını doğrular.
Üretim sırasında hiçbir model API'si veya üçüncü taraf veri kümesi çağrısı
yapılmaz.

## 6. PII maskeleme

`src/empathy_bench/pii_masker.py` deterministik ve idempotent bir maskeleyici
sağlar. Desteklenen yer tutucular:

| Yer tutucu | Kapsam |
|---|---|
| `[MÜŞTERİ_ADI]` | Sayın/Bay/Bayan unvanları, "Hanım/Bey" son ekleri, "adım/ismim" bağlamı ve yaygın ad sözlüğü |
| `[TCKN]` | 11 haneli kimlik numarası görünümü |
| `[TELEFON]` | Cep ve sabit hat biçimleri |
| `[TUTAR]` | `TL`, `₺`, `lira`, `TRY` ile biten para tutarları |
| `[IBAN]` | `TR` ile başlayan IBAN biçimi |
| `[E_POSTA]` | E-posta adresleri |
| `[SON_DORT_HANE]` | "son dört hane" bağlamındaki dört hane |

Zaman damgaları (`[00:12]`), madde kimlikleri (`item_01`) ve zaten maskelenmiş
yer tutucular değiştirilmez. Tohumlar yüklenirken maskeleyici yeniden uygulanır;
böylece veri dosyasında ham kişisel veri bulunmaz.

## 7. ASR ve diyalog gürültüsü

- **Zaman damgaları:** Her tur `[dd:ss]` biçiminde artan bir zaman damgası taşır.
- **Konuşmacı etiketleri:** `MÜŞTERİ` ve `TEMSİLCİ`.
- **Dolgu sözcükleri:** `eee`, `yani`, `şey`, `hı hı`, `işte`, `efendim`.
- **Noktalama ve harf:** Virgüllerin bir kısmı kaldırılır, cümle sonu
  noktalaması düşürülebilir, cümle başı küçük harfe çevrilebilir.
- **Sözcük tekrarı:** Uzun turlarda tek sözcük yinelenebilir.
- **Kesintiler:** `overtalk` varyantında müşteri cümlesi `—` ile yarıda kesilir.
- **Kimlik doğrulama:** Her çağrıda ajan müşteriden doğrulama bilgisi ister;
  müşteri `[SON_DORT_HANE]` veya `[E_POSTA]` yer tutucusuyla yanıt verir.

Gürültü kural tabanlıdır; insan konuşmasının tüm doğal çeşitliliğini temsil
ettiği iddia edilmez.

## 8. Şema (satır düzeyi)

| Alan | Açıklama |
|---|---|
| `pair_id` | Çift kimliği (`v2_pair_0000` … `v2_pair_0059`) |
| `scenario` | Senaryo anahtarı |
| `domain` | Senaryo alanı |
| `seed_id` | Vaka tohumu kimliği (`seed_01` … `seed_12`) |
| `defect` | Enjekte edilen kusur anahtarı |
| `defect_label_tr` | Kusurun Türkçe etiketi |
| `defect_strength` | Her zaman `subtle` |
| `condition` | `clean` veya `defect` |
| `seed` | Çift üretim tohumu |
| `synthetic` | Her zaman `true` |
| `semi_synthetic` | Her zaman `true` |
| `label_origin` | `kuralli_gri_alan_kusur_enjeksiyonu` |
| `human_validation` | Her zaman `false` |
| `valid_for_inference` | Her zaman `false` |
| `asr_noise` | Her zaman `true` |
| `pii_masked` | Her zaman `true` |
| `turns` | `timestamp`, `speaker`, `role` ve `text` içeren tur listesi |

## 9. İnsan doğrulama altyapısı

v0.2.0 ile birlikte insan hakem değerlendirmesi için altyapı eklenmiştir;
ancak **gerçek bir insan hakem çalışması henüz yapılmamıştır.**

- `scripts/export_annotation_batch.py`, v2 veri kümesinden tabakalı ve kör bir
  örneklem seçer (varsayılan 40 çağrı: 20 temiz, 20 kusurlu; her kusur türünden
  4 çağrı).
- Formda `pair_id`, `condition`, `defect`, `scenario` veya model puanı
  bulunmaz; yalnızca `annotation_id`, maskeli transkript, 13 madde, hakem kodu,
  not ve güven alanları bulunur.
- Eşleme ayrı bir `kor_anahtar.json` dosyasında tutulur ve form dağıtımına dahil
  edilmez.
- `scripts/evaluate_human_agreement.py`, sıralı Krippendorff alfası, Cohen
  kappası ve Spearman korelasyonunu hesaplar. Çıktılar pilot niteliktedir ve
  `valid_for_inference: false` bayrağını otomatik olarak kaldırmaz.

Ayrıntılı protokol: [`docs/insan_hakem_protokolu.md`](insan_hakem_protokolu.md).

## 10. Kullanım amaçları

**Uygun kullanım:**

- Türkçe transkript empati puanlama istemlerinin ve EAS-T v2'nin gri alan
  kusurlarına duyarlılığını incelemek;
- Aynı vaka tohumunun temiz ve empati kusurlu çağrısını karşılaştırmak;
- ASR gürültüsü ve zaman damgalı transkript biçiminin puanlamaya etkisini
  sınamak;
- İnsan hakem prototipini ve uyum metriklerini geliştirmek.

**Uygun olmayan kullanım:**

- Gerçek çağrı merkezi performansı, çalışan performansı veya model sıralaması
  iddiası;
- İnsan hakem değerlendirmesi, psikometrik geçerlik veya klinik ölçüm yerine
  kullanmak;
- Yanlış bilgilendirme, uyum, kimlik doğrulama, satış veya çözüm kalitesi
  ölçümü.

## 11. Etik, gizlilik ve önyargı

- **Kişisel veri:** Yoktur. Tohumlar PII maskeli yer tutucularla yazılmıştır;
  maskelenmiş kalması için maskeleyici yeniden uygulanır.
- **Şirket/marka adı:** Yoktur.
- **Üçüncü taraf veri:** Kullanılmamıştır; ham veya türetilmiş üçüncü taraf
  kayıt dağıtılmaz.
- **İnsan katılımcı:** Yoktur; etik kurul onayı gerektiren bir insan
  araştırması değildir.
- **Önyargı:** Senaryolar belirli çağrı merkezi alanlarını temsil eder;
  kültürel, lehçe veya sosyoekonomik çeşitlilik sistematik olarak
  örneklenmemiştir. Kural tabanlı ASR gürültüsü gerçek ASR hatalarının
  çeşitliliğini sınırlar.

## 12. Doğrulama ve sınırlılıklar

- İnsan hakem doğrulaması **yoktur**; altyapı hazırdır, sonuç yoktur.
- Etiketler kural tabanlı kusur enjeksiyonundan gelir; gerçek çağrılardaki
  doğal empati kusurlarını temsil ettiği iddia edilmez.
- Gri alan kusurları kaba kalıplardan daha örtüktür, ancak yine de kural
  tabanlıdır; temiz ve kusurlu sürümler aynı tohumu paylaştığı için bazı
  yüzeysel ipuçları korunabilir.
- 60 çift tek bir tohumla (2026) üretilmiştir; alternatif parafraz kümeleri
  yoktur.
- v2 üzerinde istenen dört model (Gemini Decision 1, Jev 1.14, Hy4 flash,
  MiMo-V2.6-Flash) 21 Aralık 2026'da çalıştırılmıştır; her model 120/120 görevi
  tamamlamıştır (480 satır). Sonuçlar `valid_for_inference: false` taşır ve
  insan hakem verisi yoktur; model sonuçları tanımlayıcıdır ve v1 sonuçları
  v2'ye taşınamaz. Model listesi `configs/models_v2.json` dosyasındadır
  (ucuz sohbet yuvalarında Hy4 flash ve MiMo-V2.6-Flash).
- Tüm çıktılar `valid_for_inference: false` taşır.

## 13. Bakım ve lisans

- Veri kümesi `scripts/generate_realistic_dataset.py` ile deterministik olarak
  yeniden üretilebilir; CI veri dosyalarının değişmeden kaldığını doğrular.
- Kaynak kod MIT lisanslıdır. EDÖ'den türetilen rubrik dosyaları CC BY-NC 4.0
  kapsamındadır; ayrıntılar `NOTICE.md` ve `LICENSE` dosyalarındadır.

## 14. Ek: v1 arşivi

v1 veri kümesi (`data/sentetik_cagri_ciftleri_v1.jsonl`) ve v1 rubriği
(`rubrics/eas_t_transcript_v1.json`) v0.1.0'daki hâliyle değiştirilmeden
korunur. v1, 12 şablon senaryo × 5 kusur = 60 çift (120 çağrı) içerir; tamamen
şablon tabanlıdır, zaman damgası ve ASR gürültüsü yoktur. v1 sonuçları yalnızca
v1 veri kümesine aittir.
