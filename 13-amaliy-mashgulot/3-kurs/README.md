# 13-amaliy mashg‘ulot. Raqobatning ayrim matematik modellariga doir masalalar

[Mashg‘ulotlar ro‘yxati](../../README.md) · Matematik modellashtirish · 3-kurs · 1-qism

Cheklangan resurs va bozor uchun raqobat modellarini tuzish, muvozanatning yagonaligi va dinamik turg‘unligini farqlash.

Jadvaldagi misolni tanlang va tegishli Python faylini yuklab oling. Word faylidagi QR kodlar ham shu dasturlarni ochadi.

| Misol | Hisoblash usuli | Kirish | Namuna | Natija |
| --- | --- | --- | ---: | --- |
| [1. Kurno duopoliyasida muvozanat](01_kurno.py) | Kramer formulasi va qoldiq | Birinchi xarajat | `25` | Birinchi hajm — 23.33333 |
| [2. Bir vaqtda yangilanadigan javoblar](02_moslashuv.py) | Xos qiymatlar | Moslashuv tezligi | `0.8` | Spektral abssissa — -0.4 |
| [3. Nochiziqli xarajat va simmetrik muvozanat](03_xarajat.py) | Oraliqni teng ikkiga bo‘lish | Talab parametri | `70` | Bitta korxona hajmi — 10 |
| [4. Bozor ulushining replikator modeli](04_bozor.py) | Eyler va Runge–Kutta usullari | Vaqt | `3` | Birinchi ulush — 0.4499404 |
| [5. Ikki tur raqobatida boshlang‘ich ustunlik](05_resurs.py) | Sistemani Runge–Kutta usuli bilan integrallash | Vaqt | `3` | Birinchi zichlik — 0.4488929 |

## Ishga tushirish

Python 3 standart kutubxonasi yetarli. Faylni IDLE muharririda ochib, F5 tugmasini bosing. Terminalda fayl saqlangan papkaga kirib, masalan, quyidagi buyruqni bajaring.

```bash
python 01_kurno.py
```

Dastlab asosiy masalaning natijasi, keyin tekshiruv va grafik uchun yettita qiymat chiqariladi. Yangi hisob uchun dastur oxiridagi `x` qiymatini o‘zgartiring. Kasrni Python dasturida nuqta bilan yozing. Natijalarni solishtirganda oraliq qiymatlarni yaxlitlamang.
