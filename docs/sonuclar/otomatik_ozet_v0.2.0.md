# Empati Ölçüm Sonuçları – Güncel Çalışma (Aralık 2026)

*Sürüm: `v0.2.0` (güncel yarı-sentetik karşılaştırma)*

## Bu tablo ne anlatıyor?

Bu tablolar, dört modelin 60 temiz/empati kusurlu çağrı çiftindeki (120 çağrı) empati puanlarını karşılaştırır. Her çiftte aynı çağrının temiz ve empati kusuru verilmiş sürümü bulunur; temiz sürümün daha yüksek puan alması beklenir. Dört model de 60/60 çiftte ve beş kusur türünün her birinde 12/12 çiftte temiz sürüme daha yüksek puan verdi; bu bir doğruluk/başarı oranı değildir, kural gereği eklenen belirgin kusurlar nedeniyle tavan etkisi beklenir. Ortalama puan farkı 13-65 ölçeğinde 11,05–20,77 puan aralığındadır. Puanlar EAS-T v2 rubriğiyle üretilmiştir ve yalnızca bu yarı-sentetik/kurgusal karşılaştırmayı anlatır.

Bu sonuçlar tanımlayıcıdır: insan hakem doğrulaması yoktur ve gerçek çağrı merkezi performansı olarak okunamaz.

## İstenen dört modelin erişim durumu

| Anahtar | Model | Rol | Durum | Tamamlanan | Not |
|---|---|---|---|---:|---|
| `gemini_decision_1` | Gemini Decision 1 | decision | `completed` | 120/120 | - |
| `jev_1_14` | Jev 1.14 | decision | `completed` | 120/120 | - |
| `hy4_flash` | Hy4 flash | chat | `completed` | 120/120 | - |
| `mimo_v2_6_flash` | MiMo-V2.6-Flash | chat | `completed` | 120/120 | - |

## Model karşılaştırması (EAS-T toplam puanı, 13-65)

| Model | Rol | Çağrı | Temiz sürüme daha yüksek puan | Oran (yön farkı) | %95 Wilson GA | Temiz ort. | Kusurlu ort. | Ort. fark | Normalize fark (0-100) | Fark %95 GA |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---|
| Gemini Decision 1 | decision | 120 | 60/60 | 100.0% | 94.0%–100.0% | 48.53 | 37.48 | 11.05 | 21.24 | 9.87–12.28 |
| Hy4 flash | chat | 120 | 60/60 | 100.0% | 94.0%–100.0% | 57.18 | 36.42 | 20.77 | 39.94 | 18.10–23.27 |
| Jev 1.14 | decision | 120 | 60/60 | 100.0% | 94.0%–100.0% | 53.51 | 39.97 | 13.54 | 26.03 | 11.97–14.99 |
| MiMo-V2.6-Flash | chat | 120 | 60/60 | 100.0% | 94.0%–100.0% | 48.65 | 33.53 | 15.12 | 29.07 | 13.37–17.02 |

## Kusur türüne göre puan ayrımı

| Model | Duygusal zirvede yalnızca prosedür okuma | Kibar görünen küçümseyici ton | Somut adım yerine genel teselli | Son endişe çözülmeden kapatma | Söz kesme ve uzun monolog |
|---|---|---|---|---|---|
| Gemini Decision 1 | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |
| Hy4 flash | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |
| Jev 1.14 | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |
| MiMo-V2.6-Flash | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |

## Alt ölçek ortalamaları

| Model | Alt ölçek | Temiz ort. | Kusurlu ort. | Ort. fark |
|---|---|---:|---:|---:|
| Gemini Decision 1 | SI – Sosyal Etkileşim | 14.31 | 11.20 | 3.12 |
| Gemini Decision 1 | CB – Bilişsel Davranış | 19.88 | 15.06 | 4.82 |
| Gemini Decision 1 | EI – Duygusal Özdeşim | 14.33 | 11.23 | 3.11 |
| Hy4 flash | SI – Sosyal Etkileşim | 16.92 | 10.17 | 6.75 |
| Hy4 flash | CB – Bilişsel Davranış | 22.70 | 15.07 | 7.63 |
| Hy4 flash | EI – Duygusal Özdeşim | 17.57 | 11.18 | 6.38 |
| Jev 1.14 | SI – Sosyal Etkileşim | 15.54 | 11.64 | 3.90 |
| Jev 1.14 | CB – Bilişsel Davranış | 22.13 | 16.69 | 5.44 |
| Jev 1.14 | EI – Duygusal Özdeşim | 15.83 | 11.64 | 4.19 |
| MiMo-V2.6-Flash | SI – Sosyal Etkileşim | 14.78 | 9.82 | 4.97 |
| MiMo-V2.6-Flash | CB – Bilişsel Davranış | 19.22 | 13.55 | 5.67 |
| MiMo-V2.6-Flash | EI – Duygusal Özdeşim | 14.65 | 10.17 | 4.48 |

## Teknik ayrıntılar

> **Uyarı:** `valid_for_inference: false` (akademik çıkarım için doğrulanmamış). Bu tablolar yarı-sentetik, kurallı gri alan kusur enjeksiyonlu çağrı çiftleriyle ve EAS-T v2 ile üretilmiştir; gerçek çağrı performansı veya insan hakem doğrulaması değildir.

- Sürüm: `v0.2.0` (güncel yarı-sentetik karşılaştırma)
- Veri kümesi: `gercekci_cagri_ciftleri_v2` · Rubrik: `eas_t_transcript_v2`
- Özet şeması: `tr_empathy_bench_ozet_v2` · Durum: `yarisentetik_karsilastirma`
- Üretim zamanı (UTC): 2026-12-22T18:16:46+00:00
- Çift sayısı: 60 / çağrı sayısı: 120
- Çalıştırılan model sayısı: 4

### Çalıştırılmayan modeller (teknik kayıt)

| Anahtar | Model | Rol | Durum | Tamamlanan | Yerine |
|---|---|---|---|---:|---|
| `jev_1_13_free` | Jev 1.13 Free | decision | `çalıştırılmadı` | 0/0 | jev_1_14 |
| `subq_savant_1_4_free` | SubQ Savant 1.4 Free | chat | `çalıştırılmadı` | 0/0 | hy4_flash, mimo_v2_6_flash |

