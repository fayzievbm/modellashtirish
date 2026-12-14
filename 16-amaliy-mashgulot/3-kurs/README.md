# 16-amaliy mashg‘ulot. Matematik modellashtirishda o‘rtachalashtirish usuli. Diskret modellarga o‘tish

[Mashg‘ulotlar ro‘yxati](../../README.md) · Matematik modellashtirish · 3-kurs · 1-qism

Saqlanadigan kattalikka mos o‘rtacha qiymatni tanlash, uzluksiz masaladan ayirmali sxemaga o‘tish va barqarorlikni tekshirish.

Jadvaldagi misolni tanlang va tegishli Python faylini yuklab oling. Word faylidagi QR kodlar ham shu dasturlarni ochadi.

| Misol | Hisoblash usuli | Kirish | Namuna | Natija |
| --- | --- | --- | ---: | --- |
| [1. O‘zgaruvchan tezlikda yo‘l bo‘yicha o‘rtacha](01_ortacha.py) | Simpson va trapetsiya usullari | Notekislik | `0.4` | O‘rtacha sur’at, min/km — 1.091089 |
| [2. Qatlamli materialning samarali o‘tkazuvchanligi](02_qatlam.py) | Oraliqni teng ikkiga bo‘lish | Birinchi ulush | `0.4` | O‘tkazuvchanlik, W/(m·K) — 3.636364 |
| [3. Oshkor sxemada nomanfiylik va tebranish](03_eyler.py) | Rekurrent hisob | Qadam raqami | `3` | Diskret qiymat — -0.016 |
| [4. Issiqlik tenglamasi uchun oshkormas sxema](04_issiqlik.py) | Kramer formulasi va qoldiq | To‘r parametri | `0.4` | Birinchi tugun, °C — 56.49351 |
| [5. To‘r chastotalari va barqarorlik chegarasi](05_modalar.py) | Xos qiymatlar | Diffuziya koeffitsiyenti | `4` | Spektral abssissa — -4 |

## Ishga tushirish

Python 3 standart kutubxonasi yetarli. Faylni IDLE muharririda ochib, F5 tugmasini bosing. Terminalda fayl saqlangan papkaga kirib, masalan, quyidagi buyruqni bajaring.

```bash
python 01_ortacha.py
```

Dastlab asosiy masalaning natijasi, keyin tekshiruv va grafik uchun yettita qiymat chiqariladi. Yangi hisob uchun dastur oxiridagi `x` qiymatini o‘zgartiring. Kasrni Python dasturida nuqta bilan yozing. Natijalarni solishtirganda oraliq qiymatlarni yaxlitlamang.
