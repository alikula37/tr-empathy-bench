# Veri Kartı: Sentetik Türkçe Çağrı Çiftleri v1

> **Bayrak:** `valid_for_inference: false` · `synthetic: true` · `human_validation: false`

## 1. Özet

Bu veri kümesi, Türkçe çağrı transkriptlerinde **yalnızca empati** ile ilgili
kontrollü kusurların otomatik puanlayıcılar tarafından ayırt edilip
edilemediğini sınamak için üretilmiş 60 dengeli çiftten (120 sentetik çağrı)
oluşur. Her çiftte aynı senaryonun "temiz" ve "empati kusurlu" sürümü
bulunur. İki sürüm arasındaki tek fark, sentetik olarak enjekte edilen empati
kusurudur.

Veri kümesi gerçek çağrı, müşteri, çalışan veya şirket verisi içermez.
Etiketler insan hakemler tarafından değil, kusur enjeksiyonu kuralıyla
üretilmiştir. Bu nedenle veri kümesi gerçek çağrı merkezi performansı, insan
uzlaşması veya saha doğrulaması için kullanılamaz. Ölçüm çerçevesi olan EAS-T,
EDÖ 2022'nin bireysel öz-bildirim yapısından türetilmiş, psikometrik olarak
doğrulanmamış bir transkript uyarlamasıdır; insan hakem doğrulaması yoktur.

## 2. Motivasyon ve kapsam

- **Amaç:** Empati puanlamasının yalnızca empati boyutundaki ayrımını ölçmek.
- **Kapsam içi:** Müşterinin duygusunu fark etme ve sözle karşılama, haklılığı
  kabul etme, somut yardım, endişeyi yatıştırma, olumlu duyguya karşılık verme,
  öfke karşısında sakin kalma gibi EAS-T maddeleriyle ilişkili davranışlar.
- **Kapsam dışı:** Uyum/uyumsuzluk, kimlik doğrulama adımları, yanlış politika
  veya prosedür hataları, satış dönüşümü, çözüm süresi ve benzeri boyutlar.
  Senaryo şablonlarında gerçekçilik için kimlik doğrulama replikleri bulunur;
  ancak bunlar temiz ve kusurlu sürümde **aynıdır** ve kusur enjeksiyonuna dahil
  edilmez. Bu boyutlar için etiket üretilmemiştir.

## 3. Bileşim

| Özellik | Değer |
|---|---|
| Sürüm | `sentetik_cagri_ciftleri_v1` |
| Üretim betiği | `scripts/generate_dataset.py` |
| Tohum | `2026` |
| Çift sayısı | 60 |
| Çağrı sayısı | 120 (60 `clean`, 60 `defect`) |
| Senaryo sayısı | 12 |
| Kusur türü sayısı | 5 (her kusurdan 12 çift) |
| Her senaryo için çift sayısı | 5 (her kusur türünden 1) |
| Dil | Türkçe |
| Etiket kaynağı | `sentetik_kontrollu_kusur` |

### 3.1 Senaryolar

| Anahtar | Alan | Çift sayısı |
|---|---|---:|
| `billing_dispute` | faturalama | 5 |
| `internet_outage` | teknik destek | 5 |
| `tariff_change` | satış | 5 |
| `device_installment` | faturalama | 5 |
| `cancellation_retention` | elde tutma | 5 |
| `number_portability` | satış | 5 |
| `roaming_charge` | faturalama | 5 |
| `sim_loss` | teknik destek | 5 |
| `payment_arrangement` | faturalama | 5 |
| `fair_usage` | teknik destek | 5 |
| `device_warranty` | satış sonrası | 5 |
| `complaint_escalation` | şikâyet | 5 |

### 3.2 Empati kusurları

| Anahtar | Türkçe etiket | Uygulama özeti |
|---|---|---|
| `missing_empathy` | Empati ifadelerinin kaldırılması | Ajan turlarındaki empati işaretçisi içeren cümleler çıkarılır; yanıtlar prosedürel kalır. |
| `dismissive_tone` | Küçümseyen / duyarsız ton | Empati ifadeleri çıkarılır ve rastgele bir ajan turuna küçümseyen/duyarsız bir cümle eklenir. |
| `empty_reassurance` | İçi boş teselli / abartılı vaat | Empati ifadeleri çıkarılır ve rastgele bir ajan turuna abartılı, temelsiz bir teselli/vaat cümlesi eklenir. |
| `premature_close` | Erken kapatma | Çağrı, ilk ajan turundan sonra "Başka bir şey var mı? İyi günler." eklenerek kesilir; müşterinin sonraki endişeleri karşılıksız kalır. |
| `overtalk` | Aşırı konuşma / müşteriyi dinlememe | Rastgele bir ajan turuna uzun, konu dışı ayrıntılı bir monolog cümlesi eklenir. |

Kusur dönüşümleri `src/empathy_bench/data.py` içinde uygulanır. Her çiftin
tohumu `2026 + çift_indeksi`dir. Aynı senaryodaki temiz sürüm tüm çiftlerde
aynıdır; kusurlu sürüm ilgili kusur dönüşümüyle üretilir.

## 4. Toplama ve üretim süreci

Veri toplama yoktur; veri kümesi tamamen şablon tabanlı üretimdir:

1. 12 senaryo için müşteri ve ajan turlarından oluşan temiz Türkçe çağrı
   şablonları yazılır. Şablonlardaki adlar, son dört haneler ve tutarlar
   kurgusaldır.
2. `generate_dataset.py`, çiftleri senaryo ve kusur türüne göre dengeli
   biçimde çaprazlar (12 senaryo × 5 kusur = 60 çift).
3. Her çift için `clean` satırı temiz turları, `defect` satırı ise dönüşüm
   uygulanmış turları içerir. Satırlar `data/sentetik_cagri_ciftleri_v1.jsonl`
   dosyasına JSONL olarak yazılır.
4. Manifest `data/sentetik_cagri_ciftleri_v1_manifest.json` dosyasına üretilir.

Yeniden üretim:

```bash
python scripts/generate_dataset.py
```

## 5. Şema (satır düzeyi)

Her JSONL satırında şu alanlar bulunur:

| Alan | Açıklama |
|---|---|
| `pair_id` | Çift kimliği (`pair_0000` … `pair_0059`) |
| `scenario` | Senaryo anahtarı |
| `domain` | Senaryo alanı (faturalama, teknik destek, vb.) |
| `defect` | Enjekte edilen kusur anahtarı |
| `defect_label_tr` | Kusurun Türkçe etiketi |
| `condition` | `clean` veya `defect` |
| `seed` | Çift üretim tohumu |
| `synthetic` | Her zaman `true` |
| `label_origin` | `sentetik_kontrollu_kusur` |
| `valid_for_inference` | Her zaman `false` |
| `turns` | `role` (`customer`/`agent`) ve `text` içeren tur listesi |

## 6. Kullanım amaçları

**Uygun kullanım:**

- Türkçe transkript empati puanlama istemlerinin ve EAS-T'nin sentetik
  kusurlara duyarlılığını incelemek;
- Aynı senaryoda temiz ve empati kusurlu çağrıyı karşılaştırmak;
- Puanlama hattının (JSON şeması, olasılık ağırlıklı puanlama, özet
  istatistikler) teknik doğrulamasını yapmak.

**Uygun olmayan kullanım:**

- Gerçek çağrı merkezi performansı, çalışan performansı veya model sıralaması
  iddiası;
- İnsan hakem değerlendirmesi, psikometrik geçerlik veya klinik ölçüm yerine
  kullanmak;
- Yanlış bilgilendirme, uyum, kimlik doğrulama, satış veya çözüm kalitesi
  ölçümü.

## 7. Etik, gizlilik ve önyargı

- **Kişisel veri:** Yoktur. Adlar, hesap haneleri ve tarihler kurgusaldır.
- **Şirket/marka adı:** Yoktur.
- **İnsan katılımcı:** Yoktur; etik kurul onayı gerektiren bir insan
  araştırması değildir.
- **Önyargı:** Senaryolar belirli bir çağrı merkezi bağlamını (faturalama,
  teknik destek, satış, elde tutma) temsil eder; kültürel, lehçe veya
  sosyoekonomik çeşitlilik sistematik olarak örneklenmemiştir. Kalıp
  cümlelerin kullanımı dil çeşitliliğini sınırlar.

## 8. Doğrulama ve sınırlılıklar

- İnsan hakem doğrulaması **yoktur**; uzman içerik geçerliği çalışması
  yapılmamıştır.
- Etiketler sentetik kusur enjeksiyonundan gelir; gerçek çağrılardaki doğal
  empati kusurlarını temsil ettiği iddia edilmez.
- Temiz ve kusurlu sürümler aynı şablonu paylaştığı için yüzeysel ipuçları
  (ör. çağrı uzunluğu, uzun monolog) ayırt edici olabilir; bu durum sentetik
  kurgunun bir sonucudur.
- Veri kümesi tek bir tohumla (2026) ve tek seferde üretilmiştir; alternatif
  senaryo/parafraz varyasyonları yoktur.
- Tüm çıktılar `valid_for_inference: false` taşır.

## 9. Bakım ve lisans

- Veri kümesi `scripts/generate_dataset.py` ile deterministik olarak yeniden
  üretilebilir; CI veri dosyalarının değişmeden kaldığını doğrular.
- Kaynak kod MIT lisanslıdır. EDÖ'den türetilen rubrik dosyaları CC BY-NC 4.0
  kapsamındadır; ayrıntılar `NOTICE.md` ve `LICENSE` dosyalarındadır.
