# 8-amaliy mashg‘ulot. Mexanik modellarni variatsion prinsip va saqlanish qonunlaridan keltirib chiqarish

[Mashg‘ulotlar ro‘yxati](../../README.md) · Matematik modellashtirish · 3-kurs · 1-qism

Umumlashgan koordinatani tanlash, Lagranj funksiyasidan harakat tenglamasini olish va saqlanuvchi kattalikni topish.

Jadvaldagi misolni tanlang va tegishli Python faylini yuklab oling. Word faylidagi QR kodlar ham shu dasturlarni ochadi.

| Misol | Hisoblash usuli | Kirish | Namuna | Natija |
| --- | --- | --- | ---: | --- |
| [1. Nochiziqli mayatnik uchun Lagranj tenglamasi](01_mayatnik.py) | Sistemani Runge–Kutta usuli bilan integrallash | Vaqt, s | `0.6` | Burchak, rad — -0.1944996 |
| [2. Siklik koordinata va samarali potensial](02_orbita.py) | Oraliqni teng ikkiga bo‘lish | Impuls momenti | `4` | Muvozanat radiusi — 1.414214 |
| [3. Bog‘langan koordinatalar va massa matritsasi](03_massa.py) | Kramer formulasi va qoldiq | Bog‘lanish | `0.4` | Birinchi tezlanish — -2.065217 |
| [4. Sinov yo‘lida harakat integrali](04_ta_sir.py) | Simpson va trapetsiya usullari | Amplituda | `0.4` | Harakat integrali — 0.2251842 |
| [5. Teskari mayatnik muvozanatining spektri](05_spektr.py) | Xos qiymatlar | Bikrlik | `10` | Spektral abssissa — -0.3 |

## Ishga tushirish

Python 3 standart kutubxonasi yetarli. Faylni IDLE muharririda ochib, F5 tugmasini bosing. Terminalda fayl saqlangan papkaga kirib, masalan, quyidagi buyruqni bajaring.

```bash
python 01_mayatnik.py
```

Dastlab asosiy masalaning natijasi, keyin tekshiruv va grafik uchun yettita qiymat chiqariladi. Yangi hisob uchun dastur oxiridagi `x` qiymatini o‘zgartiring. Kasrni Python dasturida nuqta bilan yozing. Natijalarni solishtirganda oraliq qiymatlarni yaxlitlamang.
