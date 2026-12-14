# 6-amaliy mashg‘ulot. Energiyaning saqlanish qonuni asosida matematik modellar tuzish

[Mashg‘ulotlar ro‘yxati](../../README.md) · Matematik modellashtirish · 3-kurs · 1-qism

Energiya balansidan dinamik va statsionar tenglamalar keltirib chiqarish, saqlanish va dissipatsiyani sonli tekshirish.

Jadvaldagi misolni tanlang va tegishli Python faylini yuklab oling. Word faylidagi QR kodlar ham shu dasturlarni ochadi.

| Misol | Hisoblash usuli | Kirish | Namuna | Natija |
| --- | --- | --- | ---: | --- |
| [1. Nochiziqli prujinada energiya yo‘qotilishi](01_prujina.py) | Sistemani Runge–Kutta usuli bilan integrallash | Vaqt, s | `0.75` | Siljish, m — -0.01219627 |
| [2. Katta amplitudali mayatnik davri](02_mayatnik.py) | Simpson va trapetsiya usullari | Amplituda, gradus | `60` | Davr, s — 2.152875 |
| [3. O‘zgaruvchan quvvat bilan isitish](03_isitish.py) | Eyler va Runge–Kutta usullari | Vaqt, min | `6` | Harorat, °C — 49.71409 |
| [4. O‘zgaruvchan issiqlik o‘tkazuvchanlik](04_sterjen.py) | Oraliqni teng ikkiga bo‘lish | Quvvat, W | `5` | Issiq uch, °C — 61.42136 |
| [5. Ikki tugunli devor va ichki manba](05_devor.py) | Kramer formulasi va qoldiq | Manba, W | `12` | Birinchi tugun, °C — 64.30769 |

## Ishga tushirish

Python 3 standart kutubxonasi yetarli. Faylni IDLE muharririda ochib, F5 tugmasini bosing. Terminalda fayl saqlangan papkaga kirib, masalan, quyidagi buyruqni bajaring.

```bash
python 01_prujina.py
```

Dastlab asosiy masalaning natijasi, keyin tekshiruv va grafik uchun yettita qiymat chiqariladi. Yangi hisob uchun dastur oxiridagi `x` qiymatini o‘zgartiring. Kasrni Python dasturida nuqta bilan yozing. Natijalarni solishtirganda oraliq qiymatlarni yaxlitlamang.
