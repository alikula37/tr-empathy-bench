# Veri Kartı: Yarı-Sentetik Türkçe Görüşme Çiftleri (kurgusal)

> **Sade dille:** Bu veri kartı, Türkçe müşteri görüşmelerine benzeyen ancak
> tamamen kurgusal olan bir deneme veri kümesini anlatır. 12 şikâyet başlığı,
> gerçek müşteri şikâyetlerinde sık görülen konulardan esinlenilerek bu proje
> için yazılmış özgün vaka tohumlarıdır; kişiler, tutarlar ve olaylar hayal
> ürünüdür. Bu tohumlardan 60 temiz/empati kusurlu çift (120 çağrı) üretilmiştir;
> her çiftte aynı görüşmenin kusur eklenmiş sürümü bulunur. Dökümlere otomatik
> konuşma tanıma gürültüsü eklenmiştir ve ad/telefon/tutar alanlarında yer
> tutucular kullanılır. Veri yarı-sentetiktir, gerçek kişisel veri içermez;
> insan hakem değerlendirmesiyle doğrulanmamıştır ve sonuçlar gerçek çağrı
> performansı için kullanılamaz.

**Kısa terimler:** `valid_for_inference: false` "akademik çıkarım için
doğrulanmamış" demektir. **Yarı-sentetik/kurgusal veri**, gerçek şikâyet
başlıklarından esinlenilmiş vaka tohumlarından kurallarla üretilmiş, gerçek
çağrı olmayan veridir. **Rubrik (puanlama cetveli)**, her maddeye 1-5 arası
puanın hangi davranışa verileceğini tanımlar; buradaki EAS-T v2, 13 maddelik bir
öz-bildirim ölçeğinin transkriptler için uyarlanmış, psikometrik olarak
doğrulanmamış sürümüdür. **PII**, kişisel olarak tanımlanabilir bilgidir (ad,
telefon, kimlik numarası vb.); bu veri kümesinde gerçek PII yoktur, yalnızca
`[MÜŞTERİ_ADI]` gibi yer tutucular bulunur. **ASR (otomatik konuşma tanıma)**,
konuşmayı metne çeviren sistemdir; çıktısındaki yazım/noktalama hataları
dökümlerde taklit edilmiştir. **İnsan hakem doğrulaması**, bağımsız insan
değerlendiricilerin aynı transkriptleri puanlayıp uyumunun ölçülmesidir; bu
veri kümesi için henüz yapılmamıştır.

Bu dosya güncel yarı-sentetik veri kümesini ve üretim hattını anlatır. Önceki
pilot veri kümesi arşiv olarak korunmuştur; kısa notu §14'tedir.

## 1. Özet

Güncel veri kümesi, Türkçe çağrı transkriptlerinde **yalnızca empati** ile ilgili
gri alan kusurlarının otomatik puanlayıcılarda temiz sürüme göre puan ayrımı
üretip üretmediğini sınamak için üretilmiş 60 dengeli çiftten (120 çağrı) oluşur.
Her çiftte aynı vaka tohumunun "temiz" ve "empati kusurlu" sürümü bulunur.
Veri, gerçek müşteri şikayeti senaryolarından soyutlanarak oluşturulmuş özgün
vaka tohumları ve kural tabanlı ASR/diyalog gürültüsü ile üretilmiş
yarı-sentetik/gerçekçi derlem niteliğindedir: 12 özgün, kurgusal, yer tutuculu
vaka tohumu kural tabanlı diyalog, ASR gürültüsü ve gri alan kusur
enjeksiyonuyla deterministik olarak çağrılara dönüştürülür. Veri tamamen
kurgudur; kişiler, tutarlar ve olaylar hayal ürünüdür, `pii_masker` aracı ayrıca
test edilmiş bir güvenlik önlemidir ve bu veri kümesinde maskelenecek gerçek
kişisel veri yoktur.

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
  benzeri boyutlar. Kimlik doğrulama replikleri konuşma akışına yakınlık için
  transkriptte
  bulunur; ancak bu adımlar için ayrı etiket üretilmemiştir.

## 3. Sürüm ve dosya

| Sürüm | Dosya | Durum | Not |
|---|---|---|---|
| Güncel | `data/gercekci_cagri_ciftleri_v2.jsonl` | Güncel veri kümesi | Kurgusal vaka tohumları, ASR gürültüsü, zaman damgaları, gri alan kusurları |

Güncel veri kümesi (v0.2.0), model yapılandırması `configs/models_v2.json`
olan dört dil modeliyle (Gemini Decision 1, Jev 1.14, Hy4 flash,
MiMo-V2.6-Flash) 21 Aralık 2026'da çalıştırılmıştır; her model 120/120 görevi
tamamlamıştır (480 satır). Sonuçlar `docs/results/satir_duzeyi_v0.2.0.jsonl` ve
`docs/results/ozet_v0.2.0.json` altında `valid_for_inference: false` ile
tutulur; otomatik özet `docs/sonuclar/otomatik_ozet_v0.2.0.md` dosyasındadır.
İnsan hakem doğrulaması yoktur. Önceki pilot veri kümesine ait bilgiler §14
arşivindedir; bu veri kümesiyle karıştırılmamalıdır.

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
2. Tohumlar `data/seeds/v2_case_seeds.jsonl` dosyasına kişisel veri içermeyen
   yer tutucularla kaydedilir. Tutar, ad, telefon, kimlik numarası, e-posta ve
   hesap bilgisi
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

## 6. Yer tutucular ve PII maskeleyici

Veri kümesi tamamen kurgudur; tohumlarda ve çağrılarda gerçek kişisel veri
yoktur. Ad, telefon, tutar gibi alanlar baştan yer tutucularla yazılmıştır.
`src/empathy_bench/pii_masker.py` deterministik ve idempotent bir maskeleyici
sağlar; ayrıca test edilmiş bir güvenlik önlemidir. Desteklenen yer tutucular:

| Yer tutucu | Kapsam |
|---|---|
| `[MÜŞTERİ_ADI]` | Sayın/Bay/Bayan unvanları, "Hanım/Bey" son ekleri, "adım/ismim" bağlamı ve yaygın ad sözlüğü |
| `[TCKN]` | 11 haneli kimlik numarası görünümü |
| `[TELEFON]` | Cep ve sabit hat biçimleri |
| `[TUTAR]` | `TL`, `₺`, `lira`, `TRY` ile biten para tutarları |
| `[IBAN]` | `TR` ile başlayan IBAN biçimi |
| `[E_POSTA]` | E-posta adresleri |
| `[SON_DORT_HANE]` | "son dört hane" bağlamındaki dört hane |

Zaman damgaları (`[00:12]`), madde kimlikleri (`item_01`) ve zaten yer tutucu
olan alanlar değiştirilmez. Tohumlar yüklenirken maskeleyici yeniden uygulanır;
böylece veri dosyasında kişisel veri görünümü oluşmaz.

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
  bulunmaz; yalnızca `annotation_id`, yer tutuculu transkript, 13 madde, hakem kodu,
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

- **Kişisel veri:** Yoktur. Veri tamamen kurgudur; tohumlar ve çağrılar gerçek
  kişisel veri yerine `[MÜŞTERİ_ADI]`, `[TELEFON]` gibi yer tutucularla
  yazılmıştır. `pii_masker` aracı test edilmiş bir güvenlik önlemidir; bu veri
  kümesinde maskelenecek gerçek kişisel veri yoktur.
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
- v2 üzerinde dört dil modeli (Gemini Decision 1, Jev 1.14, Hy4 flash,
  MiMo-V2.6-Flash) 21 Aralık 2026'da çalıştırılmıştır; her model 120/120 görevi
  tamamlamıştır (480 satır). Sonuçlar `valid_for_inference: false` taşır ve
  insan hakem verisi yoktur; model sonuçları tanımlayıcıdır. Model listesi
  `configs/models_v2.json` dosyasındadır.
- Tüm çıktılar `valid_for_inference: false` taşır.

**Teknik bayraklar:** `valid_for_inference: false` (akademik çıkarım için
doğrulanmamış) · `synthetic: true` · `semi_synthetic: true` ·
`human_validation: false`

## 13. Bakım ve lisans

- Veri kümesi `scripts/generate_realistic_dataset.py` ile deterministik olarak
  yeniden üretilebilir; CI veri dosyalarının değişmeden kaldığını doğrular.
- Kaynak kod MIT lisanslıdır. EDÖ'den türetilen rubrik dosyaları CC BY-NC 4.0
  kapsamındadır; ayrıntılar `NOTICE.md` ve `LICENSE` dosyalarındadır.

## 14. Arşiv: önceki pilot veri kümesi (v0.1.0)

Önceki pilot veri kümesi (`data/sentetik_cagri_ciftleri_v1.jsonl`) ve v1 rubriği
(`rubrics/eas_t_transcript_v1.json`) v0.1.0'daki hâliyle değiştirilmeden korunur.
12 şablon senaryo × 5 kusur = 60 çift (120 çağrı) içerir; tamamen şablon
tabanlıdır, zaman damgası ve ASR gürültüsü yoktur. O dönemde dört istenen model
(Gemini Decision 1, Jev 1.14, GLM 5.3 Flash, Qwen3.8 Flash) HTTP 429 kota
sınırı nedeniyle çalıştırılamamış; erişilebilir iki yedek model (Jev 1.13 Free,
SubQ Savant 1.4 Free) 120/120 görevle 240 satır üretmiştir. Sonuç dosyaları
`docs/results/ozet_v0.1.0.json`, `docs/results/satir_duzeyi_v0.1.0.jsonl` ve
`docs/sonuclar/otomatik_ozet.md` altındadır; bu kayıtlar yalnızca v1 veri
kümesine aittir ve güncel v2 çalışmasına taşınamaz.
