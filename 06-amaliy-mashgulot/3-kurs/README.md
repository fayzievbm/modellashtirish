# 6-amaliy mashg‘ulot. Energiyaning saqlanish qonuni asosida matematik modellar tuzish

Energiya balansidan dinamik va statsionar tenglamalar keltirib chiqarish, saqlanish va dissipatsiyani sonli tekshirish.

Har bir fayl alohida ishlaydi. Python 3 standart kutubxonasi yetarli. Kerakli dasturni yuklab, IDLE muharririda F5 ni bosing yoki terminalda quyidagi buyruqni bajaring.

```bash
python 01_prujina.py
```

Birinchi natija yechilgan misolga tegishli. So‘ng grafik uchun yetti nuqta hisoblanadi. Yangi qiymatni sinash uchun `hisobla(x)` funksiyasiga beriladigan sonni almashtiring.

## 1. [Nochiziqli prujinada energiya yo‘qotilishi](01_prujina.py)

1 kg yukning tiklovchi kuchi −4u−10u^{3} N. Qovushqoq qarshilik koeffitsiyenti 0,4 kg/s. Yuk 0,4 m dan tinch holatda qo‘yib yuborildi. 0,75 s dagi siljishni toping.

**Kirish** — vaqt, s. **Natija** — siljish, m.

Namuna uchun `x = 0.75`. Hisob natijasi **−0,0122**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 2. [Katta amplitudali mayatnik davri](02_mayatnik.py)

Uzunligi 1 m mayatnik 60° dan tinch holatda qo‘yib yuborildi. Energiyadan foydalanib davrni hisoblang. Kichik burchak formulasini tekshiring.

**Kirish** — amplituda, gradus. **Natija** — davr, s.

Namuna uchun `x = 60`. Hisob natijasi **2,1529**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 3. [O‘zgaruvchan quvvat bilan isitish](03_isitish.py)

Issiqlik sig‘imi 3 kJ/K jism 20 °C dan isitiladi. Quvvat 36 kJ/min dan eksponensial kamayadi, koeffitsiyent 0,1 min⁻¹. Muhit 20 °C, almashinuv 0,6 kJ/(min·K). 6 minutdagi haroratni toping.

**Kirish** — vaqt, min. **Natija** — harorat, °c.

Namuna uchun `x = 6`. Hisob natijasi **49,7141**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 4. [O‘zgaruvchan issiqlik o‘tkazuvchanlik](04_sterjen.py)

Sterjen uzunligi 0,1 m, kesimi 0,001 m². Sovuq uch 20 °C. O‘tkazuvchanlik λ=10[1+0,01(T−20)] W/(m·K). Yon sirt izolyatsiyalangan. 5 W oqimda issiq uchni toping.

**Kirish** — quvvat, w. **Natija** — issiq uch, °c.

Namuna uchun `x = 5`. Hisob natijasi **61,4214**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 5. [Ikki tugunli devor va ichki manba](05_devor.py)

Devor bo‘ylab ketma-ket uch o‘tkazuvchanlik 3, 2, 4 W/K. Chekka haroratlar 80 va 20 °C. Birinchi ichki tugunda 12 W manba bor. Statsionar haroratlarni aniqlang.

**Kirish** — manba, w. **Natija** — birinchi tugun, °c.

Namuna uchun `x = 12`. Hisob natijasi **64,3077**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.
