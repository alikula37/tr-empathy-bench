# Kaynak ve Lisans Notu

## Özgün EDÖ (2022)

`rubrics/eas_2022.json` dosyasındaki 13 madde, puanlama etiketleri, alt ölçek
yapısı ve kaynak künyesi şu makaleden alınmıştır:

- Cem Malakcıoğlu (2022). *Empathy Assessment Scale*. Northern Clinics of
  Istanbul, 9(4), 358-366. DOI: 10.14744/nci.2022.55649. PMID: 36276566.
  PMC: PMC9514084.
- Makale CC BY-NC 4.0 lisansıyla yayımlanmıştır. Bu nedenle özgün maddeleri
  içeren `rubrics/eas_2022.json` ve bu maddelerden türetilen
  `rubrics/eas_t_transcript_v1.json` dosyaları yalnızca atıf yapılarak ve
  ticari olmayan amaçlarla kullanılabilir.

## EAS-T transkript uyarlaması (v1 ve v2)

`rubrics/eas_t_transcript_v1.json` ve `rubrics/eas_t_transcript_v2.json` bu depo
kapsamında üretilmiş transkript uyarlamalarıdır. Özgün EDÖ bireylerin kendi empati
eğilimlerini bildirdiği bir öz-bildirim ölçeğidir; EAS-T bağımsız bir çağrı merkezi
değerlendirme aracı değildir, psikometrik doğrulaması yapılmamıştır ve yalnızca bu
depodaki sentetik/yarı-sentetik karşılaştırma düzeneği için kullanılır. v2, v1'in
13 maddelik yapısını ve toplama formülünü korur; sıra alma (söz kesme, monolog)
ve ASR hata toleransı kurallarını ekler. Her iki rubrik de EDÖ maddelerinden
türediği için CC BY-NC 4.0 kapsamındadır ve `valid_for_inference: false` taşır.

## Sentetik ve yarı-sentetik veri ile kod

- `data/sentetik_cagri_ciftleri_v1.jsonl` ve manifest dosyası tamamen sentetik
  şablonlardan üretilmiştir; gerçek çağrı, müşteri veya çalışan verisi içermez.
- `data/gercekci_cagri_ciftleri_v2.jsonl`, manifesti ve
  `data/seeds/v2_case_seeds.jsonl` dosyası kurgusaldır: 12 şikâyet başlığı
  gerçek müşteri şikâyetlerinde sık görülen konulardan esinlenilerek bu proje
  için yazılmış özgün vaka tohumlarıdır; kişiler, tutarlar ve olaylar hayal
  ürünüdür. Kayıtlar kural tabanlı diyalog, ASR gürültüsü ve gri alan kusur
  enjeksiyonuyla üretilmiştir; ad, telefon, tutar gibi alanlarda
  `[MÜŞTERİ_ADI]`, `[TELEFON]` gibi yer tutucular kullanılır. `pii_masker`
  aracı ayrıca test edilmiş bir güvenlik önlemidir; bu veri kümesinde
  maskelenecek gerçek kişisel veri yoktur. Gerçek çağrı, müşteri, çalışan veya
  şirket verisi içermez. Hiçbir üçüncü taraf veri kümesi kullanılmamış veya
  dağıtılmamıştır. Veri ve etiketler kural tabanlıdır; insan hakem doğrulaması
  yapılmamıştır ve `valid_for_inference: false` taşır.
- v2 veri kümesi gerçek çağrı performansı, çalışan değerlendirmesi veya klinik
  ölçüm amacıyla kullanılamaz.
- Kaynak kodu MIT lisansı altındadır (`LICENSE`). Yukarıda belirtilen EDÖ
  kaynaklı rubrik dosyaları bu MIT lisansının kapsamı dışındadır.
