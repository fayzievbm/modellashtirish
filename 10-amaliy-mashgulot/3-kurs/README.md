# 10-amaliy mashg‘ulot. Izolyatsiyalangan populyatsiyalar soni dinamikasi

[Mashg‘ulotlar ro‘yxati](../../README.md) · Matematik modellashtirish · 3-kurs · 1-qism

Maltus, Ferxyulst–Pirl va umumlashgan Ferxyulst–Pirl modellarida o‘sish sur’ati va muhit sig‘imini taqqoslash.

Jadvaldagi misolni tanlang va tegishli Python faylini yuklab oling. Word faylidagi QR kodlar ham shu dasturlarni ochadi.

| Misol | Hisoblash usuli | Kirish | Namuna | Natija |
| --- | --- | --- | ---: | --- |
| [1. Maltus modelini kuzatuvlarga moslash](01_maltus.py) | Eng kichik kvadratlar | Vaqt, yil | `3` | Sonning logarifmi — 4.915 |
| [2. Ferxyulst–Pirl modeli va burilish nuqtasi](02_logistika.py) | Eyler va Runge–Kutta usullari | Vaqt, yil | `3` | Kutiladigan son — 226.7803 |
| [3. Umumlashgan modelda daraja ta’siri](03_umumlashgan.py) | Eyler va Runge–Kutta usullari | Vaqt, yil | `3` | Kutiladigan son — 280.5082 |
| [4. Uch kuzatuvdan muhit sig‘imini tiklash](04_sigim.py) | Oraliqni teng ikkiga bo‘lish | Oxirgi kuzatuv | `210` | Sig‘im, bosh — 450 |
| [5. Diskret logistikada barqarorlik yo‘qolishi](05_diskret.py) | Rekurrent hisob | Yil tartibi | `6` | Kutiladigan son — 591.738173 |

## Ishga tushirish

Python 3 standart kutubxonasi yetarli. Faylni IDLE muharririda ochib, F5 tugmasini bosing. Terminalda fayl saqlangan papkaga kirib, masalan, quyidagi buyruqni bajaring.

```bash
python 01_maltus.py
```

Dastlab asosiy masalaning natijasi, keyin tekshiruv va grafik uchun qiymatlar chiqariladi. 5-misolda yillik koeffitsiyent 2,3 ga teng. Jadvalda 0-yildan 12-yilgacha bo‘lgan 13 ta qiymat beriladi. 28-mashq uchun R ni 1.8 ga o‘zgartiring. Yangi hisob uchun dastur oxiridagi `x` qiymatini o‘zgartiring. Kasrni Python dasturida nuqta bilan yozing. Natijalarni solishtirganda oraliq qiymatlarni yaxlitlamang.
