# 7-amaliy mashg‘ulot. Harakat miqdorining saqlanish qonuni asosida modellar tuzish

Yopiq tizim va tashqi impuls ta’siridagi tizimni farqlash, tezliklarning yo‘nalishini hisobga olish.

Har bir fayl alohida ishlaydi. Python 3 standart kutubxonasi yetarli. Kerakli dasturni yuklab, IDLE muharririda F5 ni bosing yoki terminalda quyidagi buyruqni bajaring.

```bash
python 01_urilish.py
```

Birinchi natija yechilgan misolga tegishli. So‘ng grafik uchun yetti nuqta hisoblanadi. Yangi qiymatni sinash uchun `hisobla(x)` funksiyasiga beriladigan sonni almashtiring.

## 1. [Qisman elastik urilish va energiya yo‘qotilishi](01_urilish.py)

3 va 2 kg aravachalar 4 va −1 m/s tezliklarda yaqinlashadi. Tiklanish koeffitsiyenti 0,6. Urilishdan keyingi tezliklarni aniqlang.

**Kirish** — tiklanish koeffitsiyenti. **Natija** — birinchi tezlik, m/s.

Namuna uchun `x = 0.6`. Hisob natijasi **0,8**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 2. [Vaqt bo‘yicha taqsimlangan kuch impulsi](02_impuls.py)

2 kg aravachaga ikki sekund davomida F=12e^{−0,4t}#sin#(πt) N kuch ta’sir qiladi. Natijaviy impulsni toping.

**Kirish** — so‘nish, 1/s. **Natija** — impuls, n·s.

Namuna uchun `x = 0.4`. Hisob natijasi **2,0699**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 3. [O‘zgaruvchan massali aravacha](03_yigish.py)

Massasi 5 kg aravacha 4 m/s da yurib, vertikal tushayotgan donni sekundiga 1 kg dan yig‘adi. Gorizontal qarshilik −0,5u N. 3 s dagi tezlikni toping.

**Kirish** — vaqt, s. **Natija** — tezlik, m/s.

Namuna uchun `x = 3`. Hisob natijasi **1,9764**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 4. [Ichki kuchlar va nisbiy harakat](04_boglanish.py)

1 va 2 kg yuklarni 4 N/m prujina hamda 1 kg/s so‘ndirgich bog‘laydi. Nisbiy cho‘zilish 0,2 m, tezliklar teng. 0,9 s dagi cho‘zilishni toping.

**Kirish** — vaqt, s. **Natija** — nisbiy siljish, m.

Namuna uchun `x = 0.9`. Hisob natijasi **−0,023**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 5. [Takroriy qaytishlarda tezlik xaritasi](05_qaytish.py)

Koptokning birinchi tushish tezligi 8 m/s. Tiklanish koeffitsiyenti 0,9/(1+0,03u). Havo qarshiligini hisobga olmay, uch qaytishdan keyingi tezlikni toping.

**Kirish** — urilish raqami. **Natija** — tezlik moduli, m/s.

Namuna uchun `x = 3`. Hisob natijasi **3,5337**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.
