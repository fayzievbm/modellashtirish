# 9-amaliy mashg‘ulot. Ayrim mexanik sistemalarning modellari

[Mashg‘ulotlar ro‘yxati](../../README.md) · Matematik modellashtirish · 3-kurs · 1-qism

Mexanik tizimning erkinlik darajalari, bog‘lanishlari va tebranish chastotalarini aniqlash.

Jadvaldagi misolni tanlang va tegishli Python faylini yuklab oling. Word faylidagi QR kodlar ham shu dasturlarni ochadi.

| Misol | Hisoblash usuli | Kirish | Namuna | Natija |
| --- | --- | --- | ---: | --- |
| [1. Majburiy tebranishning o‘tkinchi rejimi](01_majburiy.py) | Sistemani Runge–Kutta usuli bilan integrallash | Vaqt, s | `1.5` | Siljish, m — -0.06791774 |
| [2. Ikki yukning normal chastotalari](02_modalar.py) | Oraliqni teng ikkiga bo‘lish | Bog‘lovchi bikrlik, N/m | `4` | Quyi chastota, rad/s — 2.079381 |
| [3. So‘nish rejimlari chegarasi](03_kritik.py) | Xos qiymatlar | Qarshilik, kg/s | `4` | Spektral abssissa, 1/s — -2 |
| [4. Notekis tor uchun Reley bahosi](04_tor.py) | Simpson va trapetsiya usullari | Zichlik parametri | `0.6` | Reley bahosi, 1/s² — 7.592003 |
| [5. Kuzatuvlardan so‘nish sur’atini baholash](05_dekrement.py) | Eng kichik kvadratlar | Vaqt, s | `3` | Logarifmik amplituda — 1.697 |

## Ishga tushirish

Python 3 standart kutubxonasi yetarli. Faylni IDLE muharririda ochib, F5 tugmasini bosing. Terminalda fayl saqlangan papkaga kirib, masalan, quyidagi buyruqni bajaring.

```bash
python 01_majburiy.py
```

Dastlab asosiy masalaning natijasi, keyin tekshiruv va grafik uchun yettita qiymat chiqariladi. Yangi hisob uchun dastur oxiridagi `x` qiymatini o‘zgartiring. Kasrni Python dasturida nuqta bilan yozing. Natijalarni solishtirganda oraliq qiymatlarni yaxlitlamang.
