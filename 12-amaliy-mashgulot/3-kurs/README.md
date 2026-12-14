# 12-amaliy mashg‘ulot. Raqobat modellari. Yirtqich–o‘lja, davlatlararo qurollanish poygasi va ikki armiya modeli

Ikki o‘zgaruvchili tizimlarda birinchi integral, chiziqli barqarorlik va modelning amal qilish sohasini tekshirish.

Har bir fayl alohida ishlaydi. Python 3 standart kutubxonasi yetarli. Kerakli dasturni yuklab, IDLE muharririda F5 ni bosing yoki terminalda quyidagi buyruqni bajaring.

```bash
python 01_lotka.py
```

Birinchi natija yechilgan misolga tegishli. So‘ng grafik uchun yetti nuqta hisoblanadi. Yangi qiymatni sinash uchun `hisobla(x)` funksiyasiga beriladigan sonni almashtiring.

## 1. [Lotka–Volterra sistemasining birinchi integrali](01_lotka.py)

O‘lja va yirtqich zichliklari dastlab 2 va 1. O‘lja o‘sishi, yirtqich kamayishi va o‘zaro ta’sir koeffitsiyentlari birlik. 1,5 vaqt birligidagi holatni hisoblang.

**Kirish** — vaqt. **Natija** — o‘lja zichligi.

Namuna uchun `x = 1.5`. Hisob natijasi **0,7115**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 2. [Cheklangan o‘lja va barqarorlik](02_sigim.py)

O‘lja logistika bo‘yicha o‘sadi, yirtqichning tenglamasi o‘zgarmaydi. Sig‘im 3 bo‘lganda musbat muvozanat turini aniqlang.

**Kirish** — muhit sig‘imi. **Natija** — spektral abssissa.

Namuna uchun `x = 3`. Hisob natijasi **−0,1667**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 3. [Richardson modelida o‘lchovsiz indekslar](03_richardson.py)

Ikki shartli indeksning ichki so‘nishlari 0,8 va 0,9, o‘zaro bog‘lanishlari 0,2 va 0,3. Tashqi hadlar 0,4 va 0,3. Statsionar holatni toping.

**Kirish** — tashqi had. **Natija** — birinchi indeks.

Namuna uchun `x = 0.4`. Hisob natijasi **0,6364**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 4. [Simmetrik tizimni yig‘indi va farqqa ajratish](04_farq.py)

Simmetrik indekslarning dastlabki qiymatlari 1 va 0,4. Ichki so‘nish 0,7, bog‘lanish 0,2. Tashqi hadlar yo‘q. Uch vaqt birligidagi holatni baholang.

**Kirish** — vaqt. **Natija** — birinchi indeks.

Namuna uchun `x = 3`. Hisob natijasi **0,1764**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 5. [Ikki armiya tarixiy modelida simmetriya](05_simmetriya.py)

Tarixiy modelning abstrakt ko‘rinishida p′=−0,4q va q′=−0,4p. Ikkala o‘lchovsiz qiymat dastlab 1. Simmetrik yechimni 1,5 da toping.

**Kirish** — vaqt. **Natija** — normallangan qiymat.

Namuna uchun `x = 1.5`. Hisob natijasi **0,5488**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.
