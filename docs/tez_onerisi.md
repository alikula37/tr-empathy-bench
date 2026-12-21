# YÜKSEK LİSANS TEZ ÖNERİSİ

**Tez Başlığı:** Türkçe Çağrı Merkezi Transkriptlerinde Psikometrik Rubrik Tabanlı Büyük Dil Modelleri ile Otomatik Empati Değerlendirmesi ve İnsan Hakem Geçerlik Analizi

**Öneren:** Muhammet Ali Kula

**Açık Kaynak Kıyaslama Altyapısı:** [tr-empathy-bench](https://github.com/alikula37/tr-empathy-bench)

> **Durum:** Bu belge bir tez önerisi taslağıdır. §5.2'deki ön bulgular tanımlayıcıdır; insan hakem doğrulaması yoktur ve `valid_for_inference: false` taşır.

## 1. Özet

Çağrı merkezi operasyonlarında müşteri temsilcilerinin iletişim kalitesini denetlemek amacıyla Büyük Dil Modellerinin (LLM-as-a-Judge) kullanımı hızla yaygınlaşmaktadır. Ancak mevcut endüstriyel ve akademik uygulamalar, temsilci performansını tek bir genel puan altında birleştirmekte ve psikometrik temeli belirsiz istemler (prompt) kullanmaktadır. Bu tez çalışmasının temel amacı, Türkçe çağrı merkezi transkriptlerinde yalnızca empati boyutunu ölçen, psikometrik bir çerçeveye dayalı, ASR (Otomatik Konuşma Tanıma) gürültüsüne dayanıklı ve insan hakemlerce doğrulanmış bir otomatik değerlendirme sistemi geliştirmektir.

Çalışma kapsamında, Malakcıoğlu (2022) tarafından geliştirilen 13 maddelik öz-bildirim ölçeği olan Empati Değerlendirme Ölçeği (EDÖ), çağrı dökümlerinde gözlemlenebilir temsilci davranışlarına dönüştürülerek EAS-T (Transkript Uyarlaması) rubriği oluşturulmuştur. Tamamlanan ön deneylerde (60 dengeli temiz/kusurlu çift; toplam 120 çağrı), iki karar/olasılık modeli ve iki sohbet modeli sınanmıştır. Ön bulgular, rubriğe konuşma sırası (turn-taking) ve monolog cezası kuralları eklendiğinde karar modellerinin aşırı konuşma (overtalk) kusuruna olan duyarlılığının 0,99 puandan 12,29–13,08 puan aralığına yükseldiğini ortaya koymuştur. Tezin ilerleyen aşamalarında, kör insan hakem örneklemi üzerinden hakemler arası güvenirlik (Krippendorff α, Cohen κ) ve model-hakem uyumu (Spearman ρ) sınanarak sistemin saha geçerliği kanıtlanacaktır.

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

- **AS1:** Öz-bildirim temelli bir empati ölçeğinin davranışsal transkript rubriğine dönüştürülmesi, farklı yapay zeka modellerinde örtük empati kusurlarını ayırt edebilir mi?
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

Tez önerisi öncesinde altyapı doğrulaması amacıyla iki aşamalı bir pilot deney yürütülmüştür. İlk aşamada 12 senaryo ve 5 kusur türünden (empati ifadesi eksikliği, küçümseyici ton, içi boş teselli, erken kapatma, aşırı konuşma) oluşan 60 sentetik çift (120 çağrı) sınanmıştır. İkinci aşamada ise gerçek şikayet örüntülerinden soyutlanan 12 vaka tohumu kullanılarak zaman damgalı, KVKK maskeli, ASR yazım gürültülü ve gri alan kusurları içeren 120 yarı-sentetik çağrı üretilmiş ve 4 modelle (toplam 480 değerlendirme satırı) test edilmiştir.

**Tamamlanan Ön Çalışmanın Temel Bulguları:**

- **Genel Algılama ve Ölçek Farkı:** İkinci aşama deneyinde dört modelin tamamı 60/60 çiftte temiz çağrıya kusurlu çağrıdan daha yüksek puan vermiştir. Ortalama farklar karar modellerinde 11,05 ve 13,54 puan iken, sohbet modellerinde 15,12 ve 20,77 puan olarak gerçekleşmiştir (H2 hipotezini destekler niteliktedir).
- **Sıra Alma Kurallarının Etkisi (overtalk Sıçraması):** İlk aşamada karar modelinin aşırı konuşma kusurunda yakalayabildiği ortalama fark yalnızca 0,99 puanda kalmışken, rubriğe söz kesme ve monolog sınırı eklendikten sonra bu fark karar modellerinde 12,29 ve 13,08 puana, sohbet modellerinde ise 14,00 ve 22,83 puana yükselmiştir (H1 hipotezini doğrulayan güçlü ön kanıt).
- **Kapanış Kusuru Hassasiyeti:** Diyaloğun ilerleyen turlarında (8. tur) ortaya çıkan erken kapatma kusuru, tüm modellerde en düşük puan farkını (2,93–5,42 puan aralığı) üretmiş olup bu alan insan hakem incelemesi için kritik bir odak noktası olarak belirlenmiştir.

## 6. Tez Çalışma Planı ve İş Paketleri

Ön çalışmada geliştirilen sentetik ve yarı-sentetik düzenek şu an insan hakem doğrulaması bulunmadığı için tanımlayıcı niteliktedir. Tez süreci boyunca aşağıdaki dört iş paketi (İP) 12 aylık takvimde tamamlanacaktır:

- **İP 1 – Kör İnsan Hakem Pilotu ve Uyum Analizi (1–3. Aylar):** Yarı-sentetik derlemden tabakalı örneklemle seçilen 40 kör çağrı transkripti, en az üç alan uzmanı tarafından değerlendirilecektir. Hakemler arası iç tutarlılık için sıralı Krippendorff α (≥ 0,67) ve Cohen κ (≥ 0,60), model-hakem uyumu için Spearman ρ (≥ 0,70) hesaplanacaktır.
- **İP 2 – Rubrik Kalibrasyonu ve Kapanış Hassasiyeti İyileştirmesi (4–6. Aylar):** İnsan hakem uyuşmazlıkları ve özellikle erken kapatma kusurundaki düşük varyans incelenerek rubrik çıpaları ve çok turlu bağlam ağırlıkları revize edilecektir.
- **İP 3 – Gerçek Saha Transkriptleri ile Dış Geçerlik Çalışması (7–9. Aylar):** Kurumsal iş birliği veya açık kaynaklı gerçek müşteri görüşmesi dökümleri üzerinde KVKK/PII maskeleme hattı işletilerek doğal empati kusurlarını içeren bir saha test kümesi oluşturulacak ve psikometrik yapı geçerliği (doğrulayıcı faktör analizi ve iç tutarlılık) sınanacaktır.
- **İP 4 – Çok Modlu (Ses + Metin) Genişletme ve Tez Yazımı (10–12. Aylar):** Metin tabanlı empati puanlarının akustik prosodik özelliklerle (konuşma hızı, duraklama, ses perdesi değişimi) birleştirildiği hibrit bir mimari test edilerek tez metni tamamlanacaktır.
