# 7-amaliy mashg‘ulot. Harakat miqdorining saqlanish qonuni asosida modellar tuzish

[Mashg‘ulotlar ro‘yxati](../../README.md) · Matematik modellashtirish · 3-kurs · 1-qism

Yopiq tizim va tashqi impuls ta’siridagi tizimni farqlash, tezliklarning yo‘nalishini hisobga olish.

Jadvaldagi misolni tanlang va tegishli Python faylini yuklab oling. Word faylidagi QR kodlar ham shu dasturlarni ochadi.

| Misol | Hisoblash usuli | Kirish | Namuna | Natija |
| --- | --- | --- | ---: | --- |
| [1. Qisman elastik urilish va energiya yo‘qotilishi](01_urilish.py) | Kramer formulasi va qoldiq | Tiklanish koeffitsiyenti | `0.6` | Birinchi tezlik, m/s — 0.8 |
| [2. Vaqt bo‘yicha taqsimlangan kuch impulsi](02_impuls.py) | Simpson va trapetsiya usullari | So‘nish, 1/s | `0.4` | Impuls, N·s — 2.069853 |
| [3. O‘zgaruvchan massali aravacha](03_yigish.py) | Eyler va Runge–Kutta usullari | Vaqt, s | `3` | Tezlik, m/s — 1.976424 |
| [4. Ichki kuchlar va nisbiy harakat](04_boglanish.py) | Sistemani Runge–Kutta usuli bilan integrallash | Vaqt, s | `0.9` | Nisbiy siljish, m — -0.02299703 |
| [5. Takroriy qaytishlarda tezlik xaritasi](05_qaytish.py) | Rekurrent hisob | Urilish raqami | `3` | Tezlik moduli, m/s — 3.533689 |

## Ishga tushirish

Python 3 standart kutubxonasi yetarli. Faylni IDLE muharririda ochib, F5 tugmasini bosing. Terminalda fayl saqlangan papkaga kirib, masalan, quyidagi buyruqni bajaring.

```bash
python 01_urilish.py
```

Dastlab asosiy masalaning natijasi, keyin tekshiruv va grafik uchun yettita qiymat chiqariladi. Yangi hisob uchun dastur oxiridagi `x` qiymatini o‘zgartiring. Kasrni Python dasturida nuqta bilan yozing. Natijalarni solishtirganda oraliq qiymatlarni yaxlitlamang.
