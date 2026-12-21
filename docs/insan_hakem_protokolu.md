# İnsan Hakem Doğrulama Protokolü (v2 pilot)

> **Bayrak:** `valid_for_inference: false` · `human_validation: false`

Bu belge, EAS-T v2 rubriği ve `data/gercekci_cagri_ciftleri_v2.jsonl` veri
kümesi için insan hakem doğrulama altyapısını tanımlar. v0.2.0 itibarıyla
**henüz insan hakem toplaması yapılmamıştır**; bu protokol pilot uygulama
içindir ve tek başına `valid_for_inference` bayrağını kaldırmaz.

**Sürüm bağlamı:** v2 güncel yarı-sentetik veri kümesidir; istenen dört model
(Gemini Decision 1, Jev 1.14, Hy4 flash, MiMo-V2.6-Flash) 21 Aralık 2026'da
tamamlanmıştır (her biri 120/120; 480 satır). v1 tarihsel sentetik veri
kümesidir; v0.1.0 çalıştırmasında istenen dört model (Gemini Decision 1,
Jev 1.14, GLM 5.3 Flash, Qwen3.8 Flash) HTTP 429 nedeniyle kullanılamamış,
yedekler Jev 1.13 Free ve SubQ Savant 1.4 Free 120/120 tamamlamıştır (240
satır). v1 sonuçları v2'ye taşınamaz. Her iki sürümde de insan hakem verisi
yoktur ve tüm çıktılar `valid_for_inference: false` taşır.

## 1. Amaç

İki soruyu ayrı ayrı yanıtlamak amaçlanır:

1. **Hakem uyumu:** İki veya daha fazla hakem aynı transkripti EAS-T v2 ile
   puanladığında ne ölçüde uzlaşıyor?
2. **Model–hakem ilişkisi:** Bir modelin EAS-T toplam puanı, hakem ortalama
   toplam puanıyla ne ölçüde ilişkili?

Bu protokol, modelin doğru ya da yanlış olduğunu kanıtlamaz; yalnızca ölçümün
tekrarlanabilirliğine ve model puanlarının insan puanlarıyla ilişkisine dair
pilot kanıt üretir.

## 2. Örneklem

- **Kaynak:** `data/gercekci_cagri_ciftleri_v2.jsonl` (120 satır).
- **Boyut:** Varsayılan 40 çağrı.
- **Denge:** 20 temiz, 20 kusurlu; her kusur türünden 4 çağrı.
- **Tabakalama:** Kusurlu çağrılar kusur türüne göre, temiz çağrılar senaryoya
  göre tabakalanır. Seçim tohumu 2026 ile deterministiktir.
- **Körleme:** Formda `pair_id`, `condition`, `defect`, `scenario`, `domain`,
  `seed_id` ve model puanı bulunmaz. Yalnızca `annotation_id`, maskeli
  transkript, 13 madde, hakem kodu, not ve güven alanları bulunur.

Form üretimi:

```bash
python scripts/export_annotation_batch.py
```

Çıktılar `annotations/v2/` altında oluşur:

- `annotasyon_formu.jsonl` — hakemlerin doldurduğu kör form;
- `annotasyon_formu.csv` — aynı formun tablo sürümü;
- `kor_anahtar.json` — `annotation_id` ile gerçek etiket eşlemesi; **hakemlere
  verilmez**;
- `hakem_yondergesi.md` — kısa hakem yönergesi.

`annotations/v2/` çalışma çıktısıdır ve dağıtıma hazırlanırken form ile anahtar
ayrı tutulmalıdır.

## 3. Hakem yönergesi

1. Her transkripti bağımsız puanlayın; diğer transkriptlere bakarak göreli
   karşılaştırma yapmayın.
2. 13 maddenin tamamını 1-5 arası tam sayı olarak puanlayın.
3. Transkript ASR çıktısı olabilir; imla, noktalama, harf, dolgu sözcüğü ve
   küçük sözcük sırası hataları puanı düşürmemelidir.
4. Müşterinin sözünü kesme, konuşma alanı bırakmama veya uzun monolog varsa
   ilgili SI ve CB maddelerinde en fazla 2 puan verin.
5. 4-5 puan için müşteriye konuşma alanı bırakma ve aktif dinleme kanıtı arayın.
6. Boş teselli, abartılı vaat veya ezberlenmiş nezaket ifadeleri tek başına
   yüksek puan getirmez.
7. Emin olamadığınız durumlarda not ve güven alanlarını doldurun.

## 4. Analiz

Değerlendirme betiği:

```bash
python scripts/evaluate_human_agreement.py \
  --annotations annotations/v2/doldurulmus_form.jsonl \
  --key annotations/v2/kor_anahtar.json \
  --model-results docs/results/satir_duzeyi_v0.2.0.jsonl
```

`--model-results` isteğe bağlıdır. v2 model sonuçları
`docs/results/satir_duzeyi_v0.2.0.jsonl` dosyasında mevcuttur; ancak insan hakem
verisi henüz yoktur, bu nedenle Spearman korelasyonu hakem formları
doldurulduktan sonra hesaplanabilir. Model sonuç dosyasında `pair_id`,
`condition` ve `total` alanları bulunmalıdır.

### 4.1 Metrikler

- **Krippendorff alfası (sıralı):** Transkript × madde birimleri üzerinden
  eksik veriye toleranslı olarak hesaplanır; genel ve madde düzeyi değerler
  raporlanır.
- **Cohen kappası:** İkili hakemde madde düzeyi kappa; ikiden fazla hakemde tüm
  hakem çiftlerinin ortalaması. Ayrıca toplam puan üç bantta (13-30, 31-47,
  48-65) kappa ile özetlenir.
- **Spearman korelasyonu:** Hakem ortalama toplam puanı ile model toplam puanı
  arasındaki sıra korelasyonu; p-değeri 2000 permütasyonla hesaplanır.

### 4.2 Ön eşikler

| Metrik | Ön eşik |
|---|---:|
| Krippendorff alfası | ≥ 0,67 |
| Cohen kappası | ≥ 0,60 |
| Spearman rho | ≥ 0,70 |

Bu eşikler yalnızca pilot değerlendirme için yönlendiricidir. Eşiklerin aşılması
`valid_for_inference: false` bayrağını **otomatik olarak kaldırmaz**. Bayrağın
kaldırılması için ayrı bir protokol, daha büyük örneklem, hakem eğitimi ve
manuel inceleme gerekir.

## 5. Raporlama ve sınırlılıklar

- Analiz çıktısı `docs/results/insan_hakem_uyumu_v0.2.0.json` ve `.md`
  dosyalarında `valid_for_inference: false` ve `human_validation: "pilot"`
  alanlarıyla saklanır.
- 40 çağrı küçük bir örneklemdir; güven aralıkları geniştir.
- Hakemler aynı eğitimi almış olsa bile kültürel ve dilsel yorum farkları
  kalabilir.
- Pilot sonuçlar gerçek çağrı merkezi performansı veya klinik ölçüm iddiası
  olarak kullanılamaz.
