# YÜKSEK LİSANS TEZ ÖNERİSİ

> **Sade dille:** Bu tez önerisi, Türkçe müşteri görüşmesi dökümlerinde temsilcinin empati gösterip göstermediğini otomatik olarak değerlendiren bir ölçüm aracı geliştirmeyi amaçlar. Araç, 13 maddelik bir empati ölçeğini görüşmede gözlenebilen söz ve davranışlara çeviren bir puanlama cetveline (rubrik) dayanır; yapay zekâ modellerinin bu cetvelle puanladığı sonuçlar, bağımsız insan değerlendiricilerin puanlarıyla karşılaştırılacaktır. Ön çalışmada 60 temiz/empati kusurlu çift (120 çağrı) yarı-sentetik veri üretilmiş ve dört model çalıştırılmıştır. Bu ön sonuçlar tanımlayıcıdır: veri gerçek çağrı değildir, `valid_for_inference: false` (akademik çıkarım için doğrulanmamış) taşır ve insan hakem doğrulaması henüz yapılmamıştır.

**Tez Başlığı:** Türkçe Çağrı Merkezi Transkriptlerinde Empatinin Dil Modelleriyle Ölçümü: Deneysel Bir Puanlama Cetveli ve İnsan Uzman Doğrulama Planı

**Öneren:** Muhammet Ali Kula

**Açık Kaynak Kıyaslama Altyapısı:** [tr-empathy-bench](https://github.com/alikula37/tr-empathy-bench)

> **Durum:** Bu belge bir tez önerisi taslağıdır. §5.2'deki ön bulgular güncel yarı-sentetik/kurgusal çalışmaya (60 temiz/kusurlu çift, 120 çağrı, dört dil modeli, 480 satır) aittir; tanımlayıcıdır, insan hakem doğrulaması yoktur ve `valid_for_inference: false` (akademik çıkarım için doğrulanmamış) taşır.

## 1. Özet

Çağrı merkezi operasyonlarında müşteri temsilcilerinin iletişim kalitesini denetlemek amacıyla Büyük Dil Modellerinin hakem olarak kullanılması (LLM-as-a-Judge: bir dil modelinin metinleri veya başka modellerin çıktılarını puanlaması) hızla yaygınlaşmaktadır. Ancak mevcut endüstriyel ve akademik uygulamalar, temsilci performansını tek bir genel puan altında birleştirmekte ve psikometrik temeli belirsiz istemler (prompt) kullanmaktadır. Bu tez çalışmasının temel amacı, Türkçe çağrı merkezi transkriptlerinde yalnızca empati boyutunu ölçen, psikometrik bir çerçeveye dayanmayı hedefleyen, ASR (Otomatik Konuşma Tanıma) gürültüsüne dayanıklı ve insan hakemlerce doğrulanması planlanan bir otomatik değerlendirme sistemi geliştirmektir.

Çalışma kapsamında, Malakcıoğlu (2022) tarafından geliştirilen 13 maddelik öz-bildirim ölçeği olan Empati Değerlendirme Ölçeği (EDÖ), çağrı dökümlerinde gözlemlenebilir temsilci davranışlarına dönüştürülerek EAS-T (EDÖ'nün çağrı transkriptleri için bu çalışmada geliştirilen uyarlaması) rubriği oluşturulmuştur. Güncel ön deney, gerçek müşteri şikâyet başlıklarından esinlenilerek yazılmış kurgusal 12 vaka tohumundan kural tabanlı ASR/diyalog gürültüsüyle üretilmiş 60 yarı-sentetik çift (120 çağrı) üzerinde dört dil modeliyle (iki karar/olasılık modeli Gemini Decision 1 ve Jev 1.14 ile iki sohbet modeli Hy4 flash ve MiMo-V2.6-Flash) yürütülmüştür; her model 120/120 görevi tamamlayarak toplam 480 satır üretmiştir ve tüm satırlar `valid_for_inference: false` taşır. Ön bulgular, dört modelin de 60/60 çiftte temiz sürüme kusurlu sürümden daha yüksek puan verdiğini ve her empati kusuru türünde 12/12 çiftte aynı yönde puan ayrımı gösterdiğini, ortalama EAS-T toplam farkının 11,05–20,77 puan aralığında olduğunu göstermiştir; bu bir doğruluk veya başarı oranı değildir ve kural gereği eklenen belirgin kusurlar nedeniyle tavan etkisi beklenir. Aşırı konuşma (overtalk) kusurundaki ortalama fark karar modellerinde 12,29–13,08 puandır. Bu sonuçlar tanımlayıcıdır; rubrik ve veri kümesi bu çalışmada birlikte kurulduğu için kurallara nedensel atıf yapılamaz. Tezin ilerleyen aşamalarında, kör insan hakem örneklemi üzerinden hakemler arası güvenirlik (Krippendorff α, Cohen κ) ve model-hakem uyumu (Spearman ρ) sınanarak sistemin saha geçerliği için kanıt aranacaktır.

**Anahtar Kelimeler:** Doğal Dil İşleme, Büyük Dil Modelleri, LLM-as-a-Judge, Empati Ölçümü, Çağrı Merkezi Analitiği, Psikometrik Geçerlik.

## 2. Problemin Tanımı ve Tezin Amacı

Çağrı merkezlerinde kalite güvence süreçleri geleneksel olarak tüm görüşmelerin yalnızca küçük bir yüzdesini dinleyebilen insan uzmanlara dayanmaktadır. Üretken yapay zeka modelleri bu süreci ölçeklendirme potansiyeli sunsa da mevcut sistemlerde üç temel metodolojik sorun bulunmaktadır:

1. **Boyut Karışıklığı:** Empati becerisi; kimlik doğrulama, mevzuat uyumu, doğru bilgi aktarma ve satış başarısı gibi operasyonel metriklerle aynı potada eritilerek yorumlanamaz hale getirilmektedir.
2. **Kuramsal Dayanak Eksikliği:** Dil modellerine verilen "1 ile 5 arasında empati puanı ver" şeklindeki genel yönergeler, psikoloji literatüründeki çok boyutlu empati (bilişsel, duygusal ve sosyal etkileşim) yapısını yansıtmamaktadır.
3. **Konuşma Dinamiği ve Gürültü Hassasiyeti:** Gerçek çağrı transkriptleri ASR kaynaklı yazım bozuklukları, dolgu sözcükleri ve konuşmacıların birbirinin sözünü kesmesi gibi yapısal özellikler barındırır. Standart metin puanlayıcılar yazım hatalarını cezalandırırken, temsilcinin müşteriye söz hakkı vermediği uzun monologları gözden kaçırabilmektedir.

Bu tezin amacı; bu üç sorunu çözmek üzere Türkçe çağrı transkriptlerine özgü çok boyutlu bir değerlendirme rubriği geliştirmek, farklı model mimarilerinin (olasılık dağılımı üreten karar modelleri ile tam sayı üreten sohbet modelleri) puanlama davranışlarını karşılaştırmak ve kör insan hakem verileriyle aracın psikometrik geçerliğini ortaya koymaktır.

## 3. Literatür Taraması ve Araştırma Boşluğu

Empati kavramının ölçümü psikoloji ve sağlık bilimleri literatüründe uzun yıllar bireylerin kendi eğilimlerini beyan ettiği öz-bildirim anketleriyle yürütülmüştür. Türk kültürüne ve dil yapısına özgü olarak geliştirilen 13 maddelik ve üç faktörlü (Sosyal Etkileşim, Bilişsel Davranış, Duygusal Özdeşim) ölçek, yüksek iç tutarlılık sunmasına karşın bireysel öz-bildirime dayanması nedeniyle üçüncü bir gözün çağrı transkriptini puanlaması için doğrudan kullanılamaz.

Hesaplamalı dilbilim tarafında ise İngilizce ruh sağlığı destek yazışmalarını duygusal tepki, yorumlama ve keşif mekanizmalarıyla ayrıştıran EPITOME (Sharma vd., 2020) çerçevesi öne çıkmaktadır. Ancak bu yapı, kimlik doğrulama ve prosedür takibi gerektiren kurumsal Türkçe çağrı merkezi diyaloglarına birebir uyumlu değildir. Diğer yandan büyük dil modellerinin hakem olarak kullanıldığı (LLM-as-a-Judge) çalışmalarda (Zheng vd., 2023), modellerin yanıt uzunluğuna duyarlılık ve kalibrasyon yanlılıkları taşıdığı gösterilmiştir.

Türkiye'deki konuşma ve duygu analizi literatürü incelendiğinde ise çalışmaların büyük ölçüde metin tabanlı empati yerine ses sinyalinden temel duygu tanımaya (kızgın, üzgün, nötr vb.) odaklandığı görülmektedir. Boğaziçi Üniversitesi (BUEMODB), İTÜ (ITUDB) ve yakın dönemde yayımlanan TURK-SER (2026) derlemleri akustik duygu sınıflandırması için önemli kaynaklar sunsa da, temsilcinin müşteri duygusuna verdiği çok turlu ve çok boyutlu empatik karşılığı transkript düzeyinde ölçen açık bir kıyaslama düzeneği bulunmamaktadır.

## 4. Araştırma Soruları ve Hipotezler

Bu çalışma aşağıdaki araştırma sorularına ve sınanabilir hipotezlere odaklanmaktadır:

- **AS1:** Öz-bildirim temelli bir empati ölçeğinin davranışsal transkript rubriğine dönüştürülmesi, farklı yapay zeka modellerinde empati kusuru eklenmiş çağrılara temiz sürüme göre daha düşük puan / puan ayrımı üretebilir mi?
- **AS2:** Konuşma sırası alma (turn-taking) kuralları ve ASR gürültü toleransı, modellerin özellikle söz kesme ve monolog kusurlarına yönelik puanlama hassasiyetini nasıl etkiler?
- **AS3:** Olasılık dağılımından beklenen değer hesaplayan karar modelleri ile doğrudan tam sayı üreten sohbet modellerinin puanları, insan uzman değerlendirmeleriyle hangi düzeyde uyum gösterir?

**Hipotezler:**

- **H1:** Rubrik çıpalarına konuşma sırası alma ve monolog kısıtları eklendiğinde, modellerin aşırı konuşma (overtalk) kusuruna verdiği puan cezası istatistiksel olarak anlamlı düzeyde artacaktır.
- **H2:** Token olasılıklarından beklenen değer üreten karar modelleri, tam sayı üreten sohbet modellerine kıyasla daha dar varyanslı ve kalibre edilmiş fark puanları üretecektir.
- **H3:** ASR gürültüsü altında davranışsal çıpalarla yönlendirilen dil modelleri, kör insan hakemlerin ortalama puanlarıyla yüksek sıra korelasyonu (ρ ≥ 0,70) sergileyecektir.

## 5. Yöntem ve Tamamlanan Ön Çalışma Bulguları

### 5.1 Ölçüm Aracı ve Puanlama Mimarisi

Özgün 13 maddelik ölçeğin alt boyut dağılımı (4 Sosyal Etkileşim, 5 Bilişsel Davranış, 4 Duygusal Özdeşim) ve 1–5 Likert toplama formülü (13–65 puan aralığı) korunarak her madde için gözlemlenebilir temsilci davranışını tanımlayan rubrik geliştirilmiştir. Sistemde iki farklı çıkarım mimarisi kurgulanmıştır:

1. **Karar Modelleri (Decisions API):** Her madde için 1–5 basamaklarının token olasılıkları alınarak beklenen değer (\(\sum \text{etiket} \times \text{olasılık}\)) hesaplanır.
2. **Sohbet Modelleri (Chat API):** Tüm maddeler ve davranışsal çıpalar tek bir yapılandırılmış Türkçe istemde verilerek tam sayı JSON çıktısı alınır.

### 5.2 Kontrollü Veri Üretimi ve Ön Deney Sonuçları

Güncel ön deney, gerçek şikâyet başlıklarından esinlenilerek yazılmış kurgusal 12 vaka tohumu kullanılarak zaman damgalı, kişisel veri içermeyen yer tutuculu, ASR yazım gürültülü ve gri alan kusurları içeren 120 yarı-sentetik çağrı üzerinde yürütülmüştür. Veri tamamen kurgudur; kişiler, tutarlar ve olaylar hayal ürünüdür, `pii_masker` aracı ayrıca test edilmiş bir güvenlik önlemidir ve bu veri kümesinde maskelenecek gerçek kişisel veri yoktur. Dört dil modeli (Gemini Decision 1, Jev 1.14, Hy4 flash, MiMo-V2.6-Flash) 120/120 görevi tamamlayarak toplam 480 satır üretmiştir. Tüm satırlar `valid_for_inference: false` taşır ve insan hakem doğrulaması yoktur.

**Tamamlanan Ön Çalışmanın Temel Bulguları:**

- **Genel Puan Ayrımı:** Güncel deneyde dört modelin tamamı 60/60 çiftte temiz sürüme kusurlu sürümden daha yüksek puan vermiştir; bu bir doğruluk veya başarı oranı değildir ve kural gereği eklenen belirgin kusurlar nedeniyle tavan etkisi beklenir. Ortalama farklar karar modellerinde 11,05 (Gemini Decision 1) ve 13,54 (Jev 1.14) puan iken, sohbet modellerinde 15,12 (MiMo-V2.6-Flash) ve 20,77 (Hy4 flash) puan olarak gerçekleşmiştir; bu betimsel farklar H2'nin varyans ve kalibrasyon iddiasını tek başına sınamaz.
- **Sıra Alma Kurallarının Etkisi (overtalk):** EAS-T v2 rubriğine söz kesme ve monolog sınırı kuralları eklendiği güncel yarı-sentetik veri kümesinde aşırı konuşma kusurundaki ortalama fark karar modellerinde 12,29 (Jev 1.14) ve 13,08 (Gemini Decision 1) puana, sohbet modellerinde ise 14,00 (MiMo-V2.6-Flash) ve 22,83 (Hy4 flash) puana ulaşmıştır. Bu fark H1'e işaret eden tanımlayıcı bir ön kanıttır; rubrik ve veri kümesi birlikte kurulduğu ve istatistiksel anlamlılık testi yapılmadığı için nedensel kanıt olarak yorumlanamaz.
- **Kapanış Kusuru Hassasiyeti:** Diyaloğun ilerleyen turlarında (8. tur) ortaya çıkan erken kapatma kusuru, dört modelde de en düşük puan farkını (2,93–5,42 puan aralığı) üretmiş olup bu alan insan hakem incelemesi için kritik bir odak noktası olarak belirlenmiştir.

## 6. Tez Çalışma Planı ve İş Paketleri

Ön çalışmada geliştirilen yarı-sentetik düzenek şu an insan hakem doğrulaması bulunmadığı için tanımlayıcı niteliktedir. Tez süreci boyunca aşağıdaki dört iş paketi (İP) 12 aylık takvimde tamamlanacaktır:

- **İP 1 – Kör İnsan Hakem Pilotu ve Uyum Analizi (1–3. Aylar):** Yarı-sentetik derlemden tabakalı örneklemle seçilen 40 kör çağrı transkripti, en az üç alan uzmanı tarafından değerlendirilecektir. Hakemler arası iç tutarlılık için sıralı Krippendorff α (≥ 0,67) ve Cohen κ (≥ 0,60), model-hakem uyumu için Spearman ρ (≥ 0,70) hesaplanacaktır.
- **İP 2 – Rubrik Kalibrasyonu ve Kapanış Hassasiyeti İyileştirmesi (4–6. Aylar):** İnsan hakem uyuşmazlıkları ve özellikle erken kapatma kusurundaki düşük varyans incelenerek rubrik çıpaları ve çok turlu bağlam ağırlıkları revize edilecektir.
- **İP 3 – Gerçek Saha Transkriptleri ile Dış Geçerlik Çalışması (7–9. Aylar):** Kurumsal iş birliği veya açık kaynaklı gerçek müşteri görüşmesi dökümleri üzerinde KVKK/PII (kişisel veri) maskeleme hattı işletilerek doğal empati kusurlarını içeren bir saha test kümesi oluşturulacak ve psikometrik yapı geçerliği (doğrulayıcı faktör analizi ve iç tutarlılık) sınanacaktır.
- **İP 4 – Çok Modlu (Ses + Metin) Genişletme ve Tez Yazımı (10–12. Aylar):** Metin tabanlı empati puanlarının akustik prosodik özelliklerle (konuşma hızı, duraklama, ses perdesi değişimi) birleştirildiği hibrit bir mimari test edilerek tez metni tamamlanacaktır.

> **Arşiv notu (v0.1.0):** Önceki pilot çalışma yalnızca tarihsel kayıt amacıyla korunur; güncel yarı-sentetik bulgularla karıştırılmamalıdır.
