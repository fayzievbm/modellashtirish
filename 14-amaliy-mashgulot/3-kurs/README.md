# 14-amaliy mashg‘ulot. Epidemiya tarqalishining matematik modeli

[Mashg‘ulotlar ro‘yxati](../../README.md) · Matematik modellashtirish · 3-kurs · 1-qism

SIR sistemasida invariant sohani aniqlash, cho‘qqi va chegaraviy holatni topish, sonli sxemaning xatosini tekshirish.

Jadvaldagi misolni tanlang va tegishli Python faylini yuklab oling. Word faylidagi QR kodlar ham shu dasturlarni ochadi.

| Misol | Hisoblash usuli | Kirish | Namuna | Natija |
| --- | --- | --- | ---: | --- |
| [1. Uch bo‘limdan ikki tenglamaga o‘tish](01_sir.py) | Sistemani Runge–Kutta usuli bilan integrallash | Vaqt | `6` | Moyil ulush — 0.6189019 |
| [2. Faza egri chizig‘i va maksimal ulush](02_choqqi.py) | Simpson va trapetsiya usullari | Moyil ulush | `0.333333` | Faol ulush — 0.3140699 |
| [3. Yakuniy holatning oshkormas tenglamasi](03_chegara.py) | Oraliqni teng ikkiga bo‘lish | Boshlang‘ich moyil ulush | `0.9` | Yakuniy moyil ulush — 0.05244281 |
| [4. Faol holatdan chiqishning diskret modeli](04_tiklanish.py) | Rekurrent hisob | Qadam raqami | `6` | Faol ulush — 0.1048576 |
| [5. Yangilanishli sistemada ichki muvozanat](05_almashinuv.py) | Xos qiymatlar | Yangilanish sur’ati | `0.08` | Spektral abssissa — -0.08571429 |

## Ishga tushirish

Python 3 standart kutubxonasi yetarli. Faylni IDLE muharririda ochib, F5 tugmasini bosing. Terminalda fayl saqlangan papkaga kirib, masalan, quyidagi buyruqni bajaring.

```bash
python 01_sir.py
```

Dastlab asosiy masalaning natijasi, keyin tekshiruv va grafik uchun yettita qiymat chiqariladi. Yangi hisob uchun dastur oxiridagi `x` qiymatini o‘zgartiring. Kasrni Python dasturida nuqta bilan yozing. Natijalarni solishtirganda oraliq qiymatlarni yaxlitlamang.
