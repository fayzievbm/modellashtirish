# 9-amaliy mashg‘ulot. Ayrim mexanik sistemalarning modellari

Mexanik tizimning erkinlik darajalari, bog‘lanishlari va tebranish chastotalarini aniqlash.

Har bir fayl alohida ishlaydi. Python 3 standart kutubxonasi yetarli. Kerakli dasturni yuklab, IDLE muharririda F5 ni bosing yoki terminalda quyidagi buyruqni bajaring.

```bash
python 01_majburiy.py
```

Birinchi natija yechilgan misolga tegishli. So‘ng grafik uchun yetti nuqta hisoblanadi. Yangi qiymatni sinash uchun `hisobla(x)` funksiyasiga beriladigan sonni almashtiring.

## 1. [Majburiy tebranishning o‘tkinchi rejimi](01_majburiy.py)

1 kg yuk, 5 N/m prujina va 0,8 kg/s so‘ndirgichga 3#cos#(2t) N kuch ta’sir qiladi. Tizim tinch holatdan boshlaydi. 1,5 s dagi siljishni aniqlang.

**Kirish** — vaqt, s. **Natija** — siljish, m.

Namuna uchun `x = 1.5`. Hisob natijasi **−0,0679**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 2. [Ikki yukning normal chastotalari](02_modalar.py)

Massalar 1 va 2 kg. Tashqi prujinalar 4 va 9 N/m. Bog‘lovchi prujina 4 N/m. Quyi burchak chastotasini toping.

**Kirish** — bog‘lovchi bikrlik, n/m. **Natija** — quyi chastota, rad/s.

Namuna uchun `x = 4`. Hisob natijasi **2,0794**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 3. [So‘nish rejimlari chegarasi](03_kritik.py)

Birlik massa 4 N/m prujinaga ulangan. Qarshilik koeffitsiyenti 4 kg/s. Xarakteristik ildizlar va erkin harakat turini aniqlang.

**Kirish** — qarshilik, kg/s. **Natija** — spektral abssissa, 1/s.

Namuna uchun `x = 4`. Hisob natijasi **−2**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 4. [Notekis tor uchun Reley bahosi](04_tor.py)

Uzunligi va tarangligi birlik tor zichligi ρ=1+0,6t. Sinov shakli #sin#(πt). Asosiy burchak chastotasi kvadratini yuqoridan baholang.

**Kirish** — zichlik parametri. **Natija** — chastota kvadrati, 1/s².

Namuna uchun `x = 0.6`. Hisob natijasi **7,592**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 5. [Kuzatuvlardan so‘nish dekrementi](05_dekrement.py)

0–4 s da amplitudaning 1 cm ga nisbatidan olingan natural logarifmlar 2,31, 2,07, 1,92, 1,66 va 1,52. So‘nish sur’atini va 3 s dagi logarifmik amplitudani aniqlang.

**Kirish** — vaqt, s. **Natija** — logarifmik amplituda.

Namuna uchun `x = 3`. Hisob natijasi **1,697**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.
