# 11-amaliy mashg‘ulot. Populyatsiyalarning turlararo raqobati va o‘zaro ta’siri

[Mashg‘ulotlar ro‘yxati](../../README.md) · Matematik modellashtirish · 3-kurs · 1-qism

Turlararo ta’sir ishoralaridan model tuzish, izoklinalarni topish va muvozanatlarni mahalliy tahlil qilish.

Jadvaldagi misolni tanlang va tegishli Python faylini yuklab oling. Word faylidagi QR kodlar ham shu dasturlarni ochadi.

| Misol | Hisoblash usuli | Kirish | Namuna | Natija |
| --- | --- | --- | ---: | --- |
| [1. Birga yashash muvozanati](01_izoklina.py) | Kramer formulasi va qoldiq | Raqobat koeffitsiyenti | `0.4` | Birinchi tur zichligi — 75.55556 |
| [2. Raqobat dinamikasi va invariant soha](02_dinamika.py) | Sistemani Runge–Kutta usuli bilan integrallash | Vaqt | `3` | Birinchi tur zichligi — 55.11449 |
| [3. Simmetrik raqobatning kritik chegarasi](03_ustunlik.py) | Xos qiymatlar | Raqobat darajasi | `0.9` | Spektral abssissa — -0.05263158 |
| [4. To‘yinuvchi o‘zaro foyda](04_mutualizm.py) | Oraliqni teng ikkiga bo‘lish | Ta’sir kuchi | `0.8` | Muvozanat zichligi — 1.477033 |
| [5. Bir tomonlama foyda va kechikkan javob](05_hamkorlik.py) | Sistemani Runge–Kutta usuli bilan integrallash | Vaqt | `3` | Birinchi tur zichligi — 1.177578 |

## Ishga tushirish

Python 3 standart kutubxonasi yetarli. Faylni IDLE muharririda ochib, F5 tugmasini bosing. Terminalda fayl saqlangan papkaga kirib, masalan, quyidagi buyruqni bajaring.

```bash
python 01_izoklina.py
```

Dastlab asosiy masalaning natijasi, keyin tekshiruv va grafik uchun yettita qiymat chiqariladi. Yangi hisob uchun dastur oxiridagi `x` qiymatini o‘zgartiring. Kasrni Python dasturida nuqta bilan yozing. Natijalarni solishtirganda oraliq qiymatlarni yaxlitlamang.
