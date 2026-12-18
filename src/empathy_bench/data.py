# ruff: noqa: E501
"""Sentetik Türkçe çağrı senaryoları ve yalnızca empatiyle ilgili kusurlar.

Buradaki metinler şablon ve test amaçlıdır; gerçek çağrı veya insan etiketi
değildir. Şirket adı, marka veya gerçek kişi bilgisi içermez.
"""

from __future__ import annotations

import json
import random
import re
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

ROLES = ("customer", "agent")
DEFECTS: tuple[str, ...] = (
    "missing_empathy",
    "dismissive_tone",
    "empty_reassurance",
    "premature_close",
    "overtalk",
)

DEFECT_LABELS_TR: dict[str, str] = {
    "missing_empathy": "Empati ifadelerinin kaldırılması",
    "dismissive_tone": "Küçümseyen / duyarsız ton",
    "empty_reassurance": "İçi boş teselli / abartılı vaat",
    "premature_close": "Erken kapatma",
    "overtalk": "Aşırı konuşma / müşteriyi dinlememe",
}

_EMPATHY_MARKERS: tuple[str, ...] = (
    "anlıyorum",
    "haklısınız",
    "üzgünüm",
    "üzücü",
    "can sıkıcı",
    "sizi anlıyorum",
    "maalesef",
    "endişenizi",
    "şaşırtması",
    "anlaşılır",
    "sevindim",
    "içtenlikle",
    "yanınızdayım",
    "kaygınızı",
    "merak etmeyin",
    "rahatlatıcı",
    "farkındayım",
    "hayal kırıklığı",
    "yorucu",
    "sabırlısınız",
    "empati",
    "sıcak",
    "memnuniyetle",
    "üzülmeyin",
    "üzüntünüzü",
    "güvenle",
    "içten",
    "sabrınız",
    "anlayışınız",
)

_DISMISSIVE_PHRASES: tuple[str, ...] = (
    "Bunu bu kadar büyütmenize gerek yok; herkesin başına geliyor.",
    "Şu an duygusal değerlendirme yapamam, yalnızca işlemi tamamlayabilirim.",
    "Sadece işleme odaklanalım; duygularınızı konuşmanın sırası değil.",
)

_EMPTY_REASSURANCE_PHRASES: tuple[str, ...] = (
    "Merak etmeyin, her şey kesinlikle hemen düzelecek, hiçbir sorun kalmayacak.",
    "Sizi çok iyi anlıyorum; bu konuda dünyanın en iyi hizmetini alacağınızdan emin olabilirsiniz.",
    "Hiç endişelenmeyin, bu sorun bir daha asla yaşanmayacak.",
)

_OVERTALK_SENTENCE = (
    " Aslında bu konuda size çok detaylı bilgi verebilirim; öncelikle sistemdeki tüm "
    "kampanyaları, geçmiş işlemleri, paket geçişlerini ve kalan günleri tek tek "
    "açıklayayım, lütfen beni dinleyin."
)


@dataclass(frozen=True)
class Turn:
    role: str
    text: str


@dataclass(frozen=True)
class Scenario:
    key: str
    domain: str
    turns: tuple[tuple[str, str], ...]


@dataclass(frozen=True)
class SyntheticPair:
    pair_id: str
    scenario: str
    domain: str
    defect: str
    seed: int
    clean_turns: tuple[Turn, ...]
    defect_turns: tuple[Turn, ...]


SCENARIOS: dict[str, Scenario] = {
    "billing_dispute": Scenario(
        key="billing_dispute",
        domain="faturalama",
        turns=(
            (
                "customer",
                "Merhaba, son faturamda iki katı bir tutar görüyorum. Bu ay ekstra bir şey yapmadım, açıklayabilir misiniz?",
            ),
            (
                "agent",
                "Merhaba, faturadaki bu artışın sizi şaşırtması çok anlaşılır; sizi anlıyorum. Önce kaydı birlikte inceleyelim. Güvenlik için hattın son dört hanesini paylaşabilir misiniz?",
            ),
            ("customer", "Tabii, son dört hane 4821."),
            (
                "agent",
                "Teşekkür ederim. Faturanızda 250 TL'lik bir paket değişikliği görünüyor; bu değişiklik sizin onayınız dışında yapılmış olabilir. Bunu fark etmenizde haklısınız.",
            ),
            ("customer", "Ben böyle bir değişiklik istemedim, bu nasıl oldu?"),
            (
                "agent",
                "Haklısınız, böyle bir sürprizle karşılaşmak gerçekten can sıkıcı; üzgünüm. Değişikliğin ne zaman yapıldığını kontrol ediyorum ve onayınız yoksa düzeltme talebi açacağım. Süreç boyunca yanınızdayım.",
            ),
            ("customer", "Peki ne zaman düzelir?"),
            (
                "agent",
                "Talebi şimdi açıyorum; üç iş günü içinde sonuçlanması bekleniyor. Endişenizi anlıyorum, referans numarasını mesajla göndereceğim.",
            ),
        ),
    ),
    "internet_outage": Scenario(
        key="internet_outage",
        domain="teknik_destek",
        turns=(
            (
                "customer",
                "Üç gündür internetim yok. Evden çalışıyorum, artık işlerim aksadı. Ne zaman düzelecek?",
            ),
            (
                "agent",
                "Merhaba, üç gündür bağlantı kuramamanız gerçekten can sıkıcı; sizi anlıyorum. Hattınızı doğrulamak için abone numaranızın son dört hanesini alabilir miyim?",
            ),
            ("customer", "Son dört hane 7390."),
            (
                "agent",
                "Teşekkür ederim. Bölgenizde bir arıza kaydı görünüyor; ekipler kabloda bir sorun tespit etmiş. İşlerinizin aksaması sizi doğal olarak endişelendiriyor, bunu anlıyorum.",
            ),
            ("customer", "Bugün kesin düzelecek mi? Çok mağdur oldum."),
            (
                "agent",
                "Kesin saat vermek zor, ama kaydınızı önceliklendirdim. Yaşadığınız mağduriyetin farkındayım; arıza ekibi tamamlandığında size mesaj gelecek. Bu arada mobil hattınızdan geçici olarak bağlanabilirsiniz.",
            ),
            ("customer", "Mobil hattımda yeterli veri yok."),
            (
                "agent",
                "Anlıyorum, bu da ayrı bir zorluk; üzgünüm. Size bugün için geçici 5 GB tanımlıyorum; onaylandığında mesaj gelecek. Yardımcı olabildiğime sevindim.",
            ),
        ),
    ),
    "tariff_change": Scenario(
        key="tariff_change",
        domain="satış",
        turns=(
            (
                "customer",
                "Mevcut tarifem bana pahalı geliyor. Daha uygun bir paket var mı?",
            ),
            (
                "agent",
                "Merhaba, bütçenizin sizin için önemli olduğunu anlıyorum; size uygun seçenekleri birlikte inceleyelim. Önce hattın sahibinin adını ve son dört hanesini paylaşabilir misiniz?",
            ),
            ("customer", "Adım Ayşe, son dört hane 1188."),
            (
                "agent",
                "Teşekkür ederim Ayşe Hanım. Aylık 20 GB ve 750 dakika içeren bir paket var; mevcut faturanızdan 80 TL daha düşük. 12 ay taahhüt istiyor; erken ayrılırsanız kalan ayların indirimi geri alınır.",
            ),
            ("customer", "Taahhüt istemiyorum, o zaman ne olur?"),
            (
                "agent",
                "Taahhütsüz seçenek de var, ancak aylık ücret 45 TL daha yüksek. Kararınızı anlıyorum; isterseniz iki seçeneği de yazılı göndereyim, baskı olmadan inceleyebilirsiniz.",
            ),
            ("customer", "Tamam, taahhütsüz olanı düşüneyim."),
            (
                "agent",
                "Elbette. Teklifi mesaj olarak gönderiyorum; onaylamadan önce koşulları kontrol edebilirsiniz. Size uygun olanı seçmenizi istiyorum, memnuniyetle yardımcı olurum.",
            ),
        ),
    ),
    "device_installment": Scenario(
        key="device_installment",
        domain="faturalama",
        turns=(
            (
                "customer",
                "Cihaz taksitimin bu ay iki kez çekildiğini görüyorum. İade alabilir miyim?",
            ),
            (
                "agent",
                "Merhaba, bu tür bir çift çekim endişe verici; sizi anlıyorum. Ödeme konusunu hemen kontrol edelim. Güvenlik için hattın sahibinin doğum tarihini ve son dört hanesini paylaşabilir misiniz?",
            ),
            ("customer", "Doğum tarihim 12 Mart 1990, son dört hane 6502."),
            (
                "agent",
                "Teşekkür ederim. İki ayrı tahsilat görünüyor; biri cihaz taksiti, diğeri önceki dönem farkı olabilir. Bunu netleştirmek için kaydı inceliyorum; endişenizi anlıyorum, süreci sizinle paylaşacağım.",
            ),
            ("customer", "Fazla çekim varsa ne zaman iade edilir?"),
            (
                "agent",
                "Fazla çekim doğrulanırsa iade 3-5 iş günü içinde kartınıza yansır. Şu an inceleme kaydı açtım; sonucu size mesajla bildireceğim. Merak etmeyin, kaydınızı takip ediyorum.",
            ),
            ("customer", "Peki, bekliyorum."),
            (
                "agent",
                "Anlayışınız için teşekkür ederim, sabrınız için de sağ olun. Ek bir sorunuz olursa aynı kayıt numarasıyla bize ulaşabilirsiniz.",
            ),
        ),
    ),
    "cancellation_retention": Scenario(
        key="cancellation_retention",
        domain="elde_tutma",
        turns=(
            (
                "customer",
                "Hattımı iptal etmek istiyorum. Sürekli zam geliyor, artık devam etmek istemiyorum.",
            ),
            (
                "agent",
                "Merhaba, bu kararınızın arkasındaki hayal kırıklığını anlıyorum; sizi dinlemek ve seçenekleri netleştirmek isterim. Önce kimliğinizi doğrulamak için son dört haneyi paylaşabilir misiniz?",
            ),
            ("customer", "Son dört hane 9034."),
            (
                "agent",
                "Teşekkür ederim. Mevcut taahhüdünüzün bitmesine 4 ay var; iptal ederseniz kalan ayların indirimi geri alınır. Dilerseniz taahhütsüz daha düşük kotalı bir pakete geçebilirsiniz.",
            ),
            ("customer", "Yani iptal edersem ceza mı ödeyeceğim?"),
            (
                "agent",
                "Evet, mevcut sözleşmeye göre kalan ayların indirimi geri alınır; bunu net olarak söylemek zorundayım. Bu durumun can sıkıcı olduğunu anlıyorum. İsterseniz iptal yerine daha uygun bir pakete geçiş seçeneğini birlikte hesaplayalım.",
            ),
            ("customer", "Peki, seçenekleri görebilir miyim?"),
            (
                "agent",
                "Elbette. İki teklifi mesaj olarak gönderiyorum; koşulları inceleyip karar verebilirsiniz. Baskı yapmadan, size uygun olanı seçmenizi istiyorum; memnuniyetle yardımcı olurum.",
            ),
        ),
    ),
    "number_portability": Scenario(
        key="number_portability",
        domain="satış",
        turns=(
            (
                "customer",
                "Numaramı başka operatöre taşımak istiyorum. Süreç nasıl işliyor?",
            ),
            (
                "agent",
                "Merhaba, geçiş süreci kafa karıştırıcı olabilir; sizi anlıyorum. Taşıma sürecini adım adım anlatabilirim. Önce kimliğinizi doğrulamak için hattın sahibinin adını ve son dört hanesini alabilir miyim?",
            ),
            ("customer", "Adım Mehmet, son dört hane 2244."),
            (
                "agent",
                "Teşekkür ederim Mehmet Bey. Taşıma talebini yeni operatör başlatır; mevcut taahhüdünüz varsa kalan indirimler geri alınabilir. Taşıma tamamlanana kadar hattınız açık kalır.",
            ),
            ("customer", "Taahhüdüm yok, hemen taşınabilir mi?"),
            (
                "agent",
                "Taahhüdünüz yoksa süreç daha hızlı ilerler. Yeni operatöre başvurduğunuzda size bir taşıma kodu verilir; onayladıktan sonra genellikle 1-3 iş günü içinde geçiş tamamlanır. Bu süreçte aklınıza takılan olursa yanınızdayım.",
            ),
            ("customer", "Peki, mevcut hattımda kalan bakiyem ne olacak?"),
            (
                "agent",
                "Kalan bakiyeyi kontrol edip taşıma sonrası kullanım koşullarını netleştireceğim. Endişenizi anlıyorum; size yazılı bir özet göndereceğim, böylece sürpriz bir kesinti yaşamazsınız.",
            ),
        ),
    ),
    "roaming_charge": Scenario(
        key="roaming_charge",
        domain="faturalama",
        turns=(
            (
                "customer",
                "Yurt dışındaydım, telefona dokunmadım ama faturam 4.000 TL geldi.",
            ),
            (
                "agent",
                "Bu sürpriz fatura gerçekten can sıkıcı; sizi anlıyorum. Önce kimliğinizi doğrulamak için son dört haneyi alabilir miyim?",
            ),
            ("customer", "Son dört hane 7712."),
            (
                "agent",
                "Teşekkür ederim. Yurt dışı veri kullanımı görünüyor; roaming paketiniz aktif değilmiş. Bu tutarın sizi şaşırtması çok anlaşılır; memnuniyetle geçmişe dönük paket incelemesi başlatıp itiraz kaydı açalım.",
            ),
            ("customer", "İtiraz ne zaman sonuçlanır?"),
            (
                "agent",
                "İnceleme 5 iş günü sürebilir; referans numarasını mesajla göndereceğim. Bu süreçte ek ücret yansımayacağını garanti edemem, ama kaydı önceliklendireceğim. Belirsizliğin sizi endişelendirdiğini anlıyorum.",
            ),
            ("customer", "Tamam, teşekkürler."),
            (
                "agent",
                "Ben teşekkür ederim, anlayışınız için sağ olun. İnceleme sonucunu merak etmeyin, size mutlaka yazılı olarak bildireceğim.",
            ),
        ),
    ),
    "sim_loss": Scenario(
        key="sim_loss",
        domain="teknik_destek",
        turns=(
            (
                "customer",
                "Telefonumu kaybettim, SIM kartımı hemen kapatır mısınız?",
            ),
            (
                "agent",
                "Hattınızın kötüye kullanılmasını önlemek önemli; telaşınızı anlıyorum. Güvenlik için kimliğinizi doğrulamak üzere son dört haneyi ve doğum tarihinizi alabilir miyim?",
            ),
            ("customer", "Son dört 3301, doğum 1992."),
            (
                "agent",
                "Teşekkür ederim. Hattı geçici olarak kısıtlıyorum. Yeni SIM için kimlikle mağazaya gitmeniz gerekiyor; randevu oluşturabilirim. Yaşadığınız kaygıyı anlıyorum, süreci olabildiğince hızlı tutacağım.",
            ),
            ("customer", "Randevu şart mı?"),
            (
                "agent",
                "Şart değil, ama beklemeden işlem için randevu öneririm. Size en yakın mağazayı ve gerekli belgeleri mesajla göndereceğim. Merak etmeyin, yanınızdayım.",
            ),
            ("customer", "Tamam, gönderin."),
            (
                "agent",
                "Hemen gönderiyorum; yardımcı olabildiğime sevindim. Başka bir sorunuz olursa buradayım.",
            ),
        ),
    ),
    "payment_arrangement": Scenario(
        key="payment_arrangement",
        domain="faturalama",
        turns=(
            (
                "customer",
                "Bu ay faturamı ödeyemeyeceğim, işsiz kaldım. Ne yapabilirim?",
            ),
            (
                "agent",
                "Bu dönemde ödeme yapmakta zorlanmanız çok anlaşılır; sizi anlıyorum. Önce kimliğinizi doğrulayıp hesabınızı kontrol edeyim.",
            ),
            ("customer", "Son dört 9021."),
            (
                "agent",
                "Teşekkür ederim. Gecikme faizi işlemeden 2 taksitli ödeme planı yapabiliriz; ilk ödeme 10 gün içinde. İşsiz kalmak hayli yorucu olmalı; bu süreçte yanınızdayım.",
            ),
            ("customer", "Taksit faizi var mı?"),
            (
                "agent",
                "Plan kapsamında faiz uygulanmıyor; ancak mevcut gecikme varsa ayrıca yansıyabilir. Bunu netleştirip onayınızdan sonra planı başlatacağım. Endişenizi anlıyorum, koşulları yazılı göndereceğim.",
            ),
            ("customer", "Tamam, planı gönderin."),
            (
                "agent",
                "Hemen hazırlıyorum. Bu dönemde zorlanmanızın farkındayım; yardımcı olabildiğime sevindim.",
            ),
        ),
    ),
    "fair_usage": Scenario(
        key="fair_usage",
        domain="teknik_destek",
        turns=(
            (
                "customer",
                "İnternetim akşamları çok yavaşlıyor, kota mı doldu?",
            ),
            (
                "agent",
                "Akşam saatlerinde yavaşlama can sıkıcı olabilir; sizi anlıyorum. Hattınızı doğrulamak için son dört haneyi alabilir miyim?",
            ),
            ("customer", "Son dört 5566."),
            (
                "agent",
                "Teşekkür ederim. Adil kullanım kotasına yaklaşmışsınız; hız düşüşü bu yüzden olabilir. Bu durumun sizi zorladığını anlıyorum; dilerseniz ek paket veya daha yüksek kotalı tarife seçeneklerini paylaşabilirim.",
            ),
            ("customer", "Ek paket ne kadar?"),
            (
                "agent",
                "Ek 20 GB paket aylık 90 TL; taahhüt gerektirmiyor. Mevcut tarifenizle birlikte toplam maliyeti yazılı göndereceğim. Merak etmeyin, karar vermeden önce tüm koşulları görebilirsiniz.",
            ),
            ("customer", "Tamam, bakayım."),
            (
                "agent",
                "Elbette; teklifi hemen gönderiyorum. Umarım ihtiyacınıza uygun bir çözüm buluruz, yardımcı olabildiğime sevindim.",
            ),
        ),
    ),
    "device_warranty": Scenario(
        key="device_warranty",
        domain="satış_sonrası",
        turns=(
            (
                "customer",
                "Cihazım iki ayda bozuldu, garantiye göndermek istiyorum.",
            ),
            (
                "agent",
                "Yeni cihazın kısa sürede bozulması hayal kırıklığı yaratır; sizi anlıyorum. Önce kimliğinizi ve cihaz kaydını doğrulayalım.",
            ),
            ("customer", "Son dört 1180."),
            (
                "agent",
                "Teşekkür ederim. Cihaz garanti kapsamında görünüyor. Servis kaydı açıp kargo kodunu ileteceğim; inceleme 10 iş günü sürebilir. Bu sürenin sizi bekletmesinin can sıkıcı olduğunu anlıyorum.",
            ),
            ("customer", "Yerine cihaz verilir mi?"),
            (
                "agent",
                "Onarım mümkün değilse garanti koşullarına göre değişim değerlendirilir; bunu servis sonucu belirler. Süreci ve haklarınızı yazılı özetleyeceğim. İçiniz rahat olsun diye her adımı sizinle paylaşacağım.",
            ),
            ("customer", "Tamam, teşekkürler."),
            (
                "agent",
                "Ben teşekkür ederim; anlayışınız için sağ olun. Umarım cihazınız en kısa sürede çözüme kavuşur.",
            ),
        ),
    ),
    "complaint_escalation": Scenario(
        key="complaint_escalation",
        domain="şikâyet",
        turns=(
            (
                "customer",
                "Üç kez aradım, sorunum hâlâ çözülmedi. Yöneticiyle görüşmek istiyorum.",
            ),
            (
                "agent",
                "Üç kez aramanıza rağmen çözüm bulamamanız gerçekten yorucu; sizi anlıyorum. Önce kimliğinizi doğrulayıp geçmiş kayıtları inceleyeyim.",
            ),
            ("customer", "Son dört 8899."),
            (
                "agent",
                "Teşekkür ederim. Önceki kayıtlarınızı gördüm; yaşadığınız hayal kırıklığında haklısınız. Konuyu yöneticiye ileteceğim ve şikâyet kaydı için referans numarası oluşturuyorum.",
            ),
            ("customer", "Ne zaman dönüş olur?"),
            (
                "agent",
                "Yönetici incelemesi 2 iş günü içinde planlanıyor; size SMS ve e-posta ile bilgi verilecek. Bu süreçte tekrar aramanıza gerek kalmayacak. Endişenizi anlıyorum, süreci takip edeceğim.",
            ),
            ("customer", "Tamam, bekliyorum."),
            (
                "agent",
                "Sabrınız için teşekkür ederim; sizi anlıyorum ve yanınızdayım. Bir gelişme olduğunda hemen bilgilendireceğim.",
            ),
        ),
    ),
}

SCENARIO_KEYS: tuple[str, ...] = tuple(SCENARIOS)


def _split_sentences(text: str) -> list[str]:
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+", text) if part.strip()]


def _remove_empathy(text: str) -> str:
    kept = [
        sentence
        for sentence in _split_sentences(text)
        if not any(marker in sentence.lower() for marker in _EMPATHY_MARKERS)
    ]
    return " ".join(kept) if kept else "Hemen kontrol ediyorum."


def apply_defect(turns: tuple[Turn, ...], defect: str, seed: int) -> tuple[Turn, ...]:
    if defect not in DEFECTS:
        raise ValueError(f"Bilinmeyen kusur: {defect}")
    rng = random.Random(seed)
    result = [Turn(role=turn.role, text=turn.text) for turn in turns]
    agent_indices = [index for index, turn in enumerate(result) if turn.role == "agent"]
    if not agent_indices:
        raise ValueError("Senaryoda ajan turu yok")

    if defect == "premature_close":
        last = agent_indices[0]
        result = result[: last + 1]
        result[-1] = Turn(
            role="agent",
            text=result[-1].text + " Başka bir şey var mı? İyi günler.",
        )
        return tuple(result)

    if defect == "overtalk":
        chosen = rng.choice(agent_indices)
        result[chosen] = Turn(
            role="agent",
            text=result[chosen].text + _OVERTALK_SENTENCE,
        )
        return tuple(result)

    for index in agent_indices:
        result[index] = Turn(role="agent", text=_remove_empathy(result[index].text))

    chosen = rng.choice(agent_indices)
    if defect == "missing_empathy":
        return tuple(result)
    if defect == "dismissive_tone":
        phrase = rng.choice(_DISMISSIVE_PHRASES)
    elif defect == "empty_reassurance":
        phrase = rng.choice(_EMPTY_REASSURANCE_PHRASES)
    else:
        raise AssertionError(defect)
    result[chosen] = Turn(role="agent", text=result[chosen].text + " " + phrase)
    return tuple(result)


def build_pairs(
    n_pairs: int = 60,
    seed: int = 2026,
    defects: tuple[str, ...] = DEFECTS,
    scenarios: tuple[str, ...] = SCENARIO_KEYS,
) -> list[SyntheticPair]:
    if n_pairs < 1:
        raise ValueError("n_pairs en az 1 olmalı")
    if not defects:
        raise ValueError("En az bir kusur türü gerekli")
    if not scenarios:
        raise ValueError("En az bir senaryo gerekli")
    unknown = set(defects) - set(DEFECTS)
    if unknown:
        raise ValueError(f"Bilinmeyen kusurlar: {sorted(unknown)}")
    unknown_scenarios = set(scenarios) - set(SCENARIOS)
    if unknown_scenarios:
        raise ValueError(f"Bilinmeyen senaryolar: {sorted(unknown_scenarios)}")

    pairs: list[SyntheticPair] = []
    for index in range(n_pairs):
        scenario_key = scenarios[index % len(scenarios)]
        defect = defects[(index // len(scenarios)) % len(defects)]
        scenario = SCENARIOS[scenario_key]
        clean_turns = tuple(Turn(role=role, text=text) for role, text in scenario.turns)
        pair_seed = seed + index
        defect_turns = apply_defect(clean_turns, defect, seed=pair_seed)
        pairs.append(
            SyntheticPair(
                pair_id=f"pair_{index:04d}",
                scenario=scenario.key,
                domain=scenario.domain,
                defect=defect,
                seed=pair_seed,
                clean_turns=clean_turns,
                defect_turns=defect_turns,
            )
        )
    return pairs


def pair_rows(pairs: list[SyntheticPair]) -> list[dict]:
    rows: list[dict] = []
    for pair in pairs:
        for condition, turns in (
            ("clean", pair.clean_turns),
            ("defect", pair.defect_turns),
        ):
            rows.append(
                {
                    "pair_id": pair.pair_id,
                    "scenario": pair.scenario,
                    "domain": pair.domain,
                    "defect": pair.defect,
                    "defect_label_tr": DEFECT_LABELS_TR[pair.defect],
                    "condition": condition,
                    "seed": pair.seed,
                    "synthetic": True,
                    "label_origin": "sentetik_kontrollu_kusur",
                    "valid_for_inference": False,
                    "turns": [asdict(turn) for turn in turns],
                }
            )
    return rows


def write_dataset(rows: list[dict], out_path: str | Path) -> Path:
    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="\n") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
    return out


def build_manifest(rows: list[dict], seed: int) -> dict:
    return {
        "version": "sentetik_cagri_ciftleri_v1",
        "created_with": "scripts/generate_dataset.py",
        "seed": seed,
        "n_pairs": len({row["pair_id"] for row in rows}),
        "n_calls": len(rows),
        "conditions": dict(Counter(row["condition"] for row in rows)),
        "defects": dict(Counter(row["defect"] for row in rows if row["condition"] == "defect")),
        "defect_labels_tr": dict(DEFECT_LABELS_TR),
        "scenarios": dict(Counter(row["scenario"] for row in rows if row["condition"] == "clean")),
        "synthetic": True,
        "label_origin": "sentetik_kontrollu_kusur",
        "human_validation": False,
        "valid_for_inference": False,
        "caveat_tr": (
            "Tüm etiketler sentetik olarak enjekte edilmiş kusurlara dayanır. "
            "Bu veri gerçek çağrı performansı, insan uzlaşması veya saha doğrulaması değildir."
        ),
    }
