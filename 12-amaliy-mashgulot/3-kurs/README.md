# 12-amaliy mashg‘ulot. Raqobat modellari. Yirtqich–o‘lja, davlatlararo qurollanish poygasi va ikki armiya modeli

[Mashg‘ulotlar ro‘yxati](../../README.md) · Matematik modellashtirish · 3-kurs · 1-qism

Ikki o‘zgaruvchili tizimlarda birinchi integral, chiziqli barqarorlik va modelning amal qilish sohasini tekshirish.

Jadvaldagi misolni tanlang va tegishli Python faylini yuklab oling. Word faylidagi QR kodlar ham shu dasturlarni ochadi.

| Misol | Hisoblash usuli | Kirish | Namuna | Natija |
| --- | --- | --- | ---: | --- |
| [1. Lotka–Volterra sistemasining birinchi integrali](01_lotka.py) | Sistemani Runge–Kutta usuli bilan integrallash | Vaqt | `1.5` | O‘lja zichligi — 0.7114963 |
| [2. Cheklangan o‘lja va barqarorlik](02_sigim.py) | Xos qiymatlar | Muhit sig‘imi | `3` | Spektral abssissa — -0.1666667 |
| [3. Richardson modelida o‘lchovsiz indekslar](03_richardson.py) | Kramer formulasi va qoldiq | Tashqi had | `0.4` | Birinchi indeks — 0.6363636 |
| [4. Simmetrik tizimni yig‘indi va farqqa ajratish](04_farq.py) | Sistemani Runge–Kutta usuli bilan integrallash | Vaqt | `3` | Birinchi indeks — 0.1763528 |
| [5. Ikki armiya tarixiy modelida simmetriya](05_simmetriya.py) | Eyler va Runge–Kutta usullari | Vaqt | `1.5` | Normallangan qiymat — 0.5488116 |

## Ishga tushirish

Python 3 standart kutubxonasi yetarli. Faylni IDLE muharririda ochib, F5 tugmasini bosing. Terminalda fayl saqlangan papkaga kirib, masalan, quyidagi buyruqni bajaring.

```bash
python 01_lotka.py
```

Dastlab asosiy masalaning natijasi, keyin tekshiruv va grafik uchun yettita qiymat chiqariladi. Yangi hisob uchun dastur oxiridagi `x` qiymatini o‘zgartiring. Kasrni Python dasturida nuqta bilan yozing. Natijalarni solishtirganda oraliq qiymatlarni yaxlitlamang.
