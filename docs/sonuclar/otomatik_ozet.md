# Arşiv: Empati Ölçüm Sonuçları – İlk Pilot Çalışma (Aralık 2026)

*Sürüm: `v0.1.0` (tarihsel sentetik karşılaştırma)*

## Bu tablo ne anlatıyor?

Bu tablolar, önceki pilot çalışmada iki yedek modelin 60 sentetik temiz/empati kusurlu çağrı çiftindeki empati puanlarını karşılaştırır. Her çiftte aynı çağrının temiz ve empati kusuru verilmiş sürümü bulunur; temiz sürümün daha yüksek puan alması beklenir. Puanlar EAS-T rubriğinin ilk sürümüyle üretilmiştir ve yalnızca bu sentetik karşılaştırmayı anlatır.

Bu sonuçlar tanımlayıcıdır: insan hakem doğrulaması yoktur ve gerçek çağrı merkezi performansı olarak okunamaz.

## İstenen dört modelin erişim durumu

| Anahtar | Model | Rol | Durum | Tamamlanan | Not |
|---|---|---|---|---:|---|
| `gemini_decision_1` | Gemini Decision 1 | decision | `unavailable` | 0/120 | Kota veya kullanım sınırı nedeniyle çağrı çalıştırılamadı. |
| `jev_1_14` | Jev 1.14 | decision | `unavailable` | 0/120 | Kota veya kullanım sınırı nedeniyle çağrı çalıştırılamadı. |
| `glm_5_3_flash` | GLM 5.3 Flash | chat | `unavailable` | 0/120 | Kota veya kullanım sınırı nedeniyle çağrı çalıştırılamadı. |
| `qwen3_8_flash` | Qwen3.8 Flash | chat | `unavailable` | 0/120 | Kota veya kullanım sınırı nedeniyle çağrı çalıştırılamadı. |

## Erişilebilir yedek modeller

| Anahtar | Model | Rol | Durum | Tamamlanan | Yerine |
|---|---|---|---|---:|---|
| `jev_1_13_free` | Jev 1.13 Free | decision | `completed` | 120/120 | jev_1_14 |
| `subq_savant_1_4_free` | SubQ Savant 1.4 Free | chat | `completed` | 120/120 | cheap_chat_1, cheap_chat_2 |

## Model karşılaştırması (EAS-T toplam puanı, 13-65)

| Model | Rol | Çağrı | Algılanan çift | Oran | %95 Wilson GA | Temiz ort. | Kusurlu ort. | Ort. fark | Normalize fark (0-100) | Fark %95 GA |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---|
| Jev 1.13 Free | decision | 120 | 60/60 | 100.0% | 94.0%–100.0% | 50.18 | 36.37 | 13.81 | 26.56 | 11.67–15.97 |
| SubQ Savant 1.4 Free | chat | 120 | 60/60 | 100.0% | 94.0%–100.0% | 52.00 | 36.20 | 15.80 | 30.38 | 13.63–17.90 |

## Kusur türüne göre algılama

| Model | Empati ifadelerinin kaldırılması | Küçümseyen / duyarsız ton | İçi boş teselli / abartılı vaat | Erken kapatma | Aşırı konuşma / müşteriyi dinlememe |
|---|---|---|---|---|---|
| Jev 1.13 Free | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |
| SubQ Savant 1.4 Free | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |

## Alt ölçek ortalamaları

| Model | Alt ölçek | Temiz ort. | Kusurlu ort. | Ort. fark |
|---|---|---:|---:|---:|
| Jev 1.13 Free | SI – Sosyal Etkileşim | 14.48 | 10.50 | 3.99 |
| Jev 1.13 Free | CB – Bilişsel Davranış | 20.80 | 15.63 | 5.17 |
| Jev 1.13 Free | EI – Duygusal Özdeşim | 14.90 | 10.25 | 4.65 |
| SubQ Savant 1.4 Free | SI – Sosyal Etkileşim | 15.50 | 10.92 | 4.58 |
| SubQ Savant 1.4 Free | CB – Bilişsel Davranış | 20.60 | 14.93 | 5.67 |
| SubQ Savant 1.4 Free | EI – Duygusal Özdeşim | 15.90 | 10.35 | 5.55 |

## Teknik ayrıntılar

> **Uyarı:** `valid_for_inference: false` (akademik çıkarım için doğrulanmamış). Bu tablolar sentetik kontrollü kusurlarla ve EAS-T transkript uyarlamasıyla üretilmiştir; gerçek çağrı performansı veya insan hakem doğrulaması değildir.

- Sürüm: `v0.1.0` (tarihsel sentetik karşılaştırma)
- Veri kümesi: `sentetik_cagri_ciftleri_v1` · Rubrik: `eas_t_transcript_v1`
- Özet şeması: `tr_empathy_bench_ozet_v1` · Durum: `sentetik_karsilastirma`
- Üretim zamanı (UTC): 2026-12-18T21:13:04+00:00
- Çift sayısı: 60 / çağrı sayısı: 120
- Çalıştırılan model sayısı: 2
