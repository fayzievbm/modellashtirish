# 15-amaliy mashg‘ulot. Matematik modellashtirishda analogiya

[Mashg‘ulotlar ro‘yxati](../../README.md) · Matematik modellashtirish · 3-kurs · 1-qism

Fizik mazmuni har xil tizimlarni o‘lchovsiz ko‘rinishga keltirish va parametrlar orasidagi moslik chegaralarini aniqlash.

Jadvaldagi misolni tanlang va tegishli Python faylini yuklab oling. Word faylidagi QR kodlar ham shu dasturlarni ochadi.

| Misol | Hisoblash usuli | Kirish | Namuna | Natija |
| --- | --- | --- | ---: | --- |
| [1. Issiqlik sig‘imi va RC zanjiri](01_issiqlik.py) | Eyler va Runge–Kutta usullari | Vaqt, min | `6` | Harorat farqi, K — 10.80169 |
| [2. Prujinali yuk va RLC konturi](02_rlc.py) | Sistemani Runge–Kutta usuli bilan integrallash | Vaqt, s | `0.9` | Zaryad, C — 0.1552381 |
| [3. Issiqlik va elektr tarmoqlarida tugun usuli](03_tarmoq.py) | Kramer formulasi va qoldiq | Bog‘lanish, W/K | `2` | Birinchi harorat, °C — 72.5 |
| [4. Relaksatsiya vaqtini tajribadan tiklash](04_teskari.py) | Oraliqni teng ikkiga bo‘lish | Qoldiq ulush | `0.45` | Vaqt doimiysi, s — 7.514016 |
| [5. Gidravlik analogiyaning chiziqlilik chegarasi](05_gidravlika.py) | Eyler va Runge–Kutta usullari | Vaqt, min | `3` | Sath, m — 1.96 |

## Ishga tushirish

Python 3 standart kutubxonasi yetarli. Faylni IDLE muharririda ochib, F5 tugmasini bosing. Terminalda fayl saqlangan papkaga kirib, masalan, quyidagi buyruqni bajaring.

```bash
python 01_issiqlik.py
```

Dastlab asosiy masalaning natijasi, keyin tekshiruv va grafik uchun yettita qiymat chiqariladi. Yangi hisob uchun dastur oxiridagi `x` qiymatini o‘zgartiring. Kasrni Python dasturida nuqta bilan yozing. Natijalarni solishtirganda oraliq qiymatlarni yaxlitlamang.
