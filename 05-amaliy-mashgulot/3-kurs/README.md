# 5-amaliy mashg‘ulot. Massa va impulsning saqlanish qonunlari asosida matematik modellar tuzish

[Mashg‘ulotlar ro‘yxati](../../README.md) · Matematik modellashtirish · 3-kurs · 1-qism

Nazorat hajmiga kiruvchi va undan chiquvchi oqimlar yordamida massa, konsentratsiya va kuchni hisoblash.

Jadvaldagi misolni tanlang va tegishli Python faylini yuklab oling. Word faylidagi QR kodlar ham shu dasturlarni ochadi.

| Misol | Hisoblash usuli | Kirish | Namuna | Natija |
| --- | --- | --- | ---: | --- |
| [1. O‘zgaruvchi hajmda massa balansi](01_aralashma.py) | Eyler va Runge–Kutta usullari | Vaqt, min | `15` | Tuz massasi, g — 189.1716 |
| [2. Ikki idish orasidagi almashinuv](02_tizim.py) | Sistemani Runge–Kutta usuli bilan integrallash | Vaqt, min | `9` | Birinchi massa, g — 20.06361 |
| [3. Taqsimlangan tezlik va impuls oqimi](03_oqim.py) | Simpson va trapetsiya usullari | Profil darajasi | `4` | Impuls oqimi, N — 6.031858 |
| [4. Tarmoqlangan quvurda sarf taqsimoti](04_ajralish.py) | Oraliqni teng ikkiga bo‘lish | Kirish, l/s | `6` | Birinchi sarf, l/s — 3.194772 |
| [5. Quvur tirsagidagi tayanch reaksiyalari](05_tayanch.py) | Kramer formulasi va qoldiq | Massa sarfi, kg/s | `5` | Birinchi kuch, N — -31.25 |

## Ishga tushirish

Python 3 standart kutubxonasi yetarli. Faylni IDLE muharririda ochib, F5 tugmasini bosing. Terminalda fayl saqlangan papkaga kirib, masalan, quyidagi buyruqni bajaring.

```bash
python 01_aralashma.py
```

Dastlab asosiy masalaning natijasi, keyin tekshiruv va grafik uchun yettita qiymat chiqariladi. Yangi hisob uchun dastur oxiridagi `x` qiymatini o‘zgartiring. Kasrni Python dasturida nuqta bilan yozing. Natijalarni solishtirganda oraliq qiymatlarni yaxlitlamang.
