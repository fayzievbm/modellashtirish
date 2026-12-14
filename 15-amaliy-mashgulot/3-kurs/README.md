# 15-amaliy mashg‘ulot. Matematik modellashtirishda analogiya

Fizik mazmuni har xil tizimlarni o‘lchovsiz ko‘rinishga keltirish va parametrlar orasidagi moslik chegaralarini aniqlash.

Har bir fayl alohida ishlaydi. Python 3 standart kutubxonasi yetarli. Kerakli dasturni yuklab, IDLE muharririda F5 ni bosing yoki terminalda quyidagi buyruqni bajaring.

```bash
python 01_issiqlik.py
```

Birinchi natija yechilgan misolga tegishli. So‘ng grafik uchun yetti nuqta hisoblanadi. Yangi qiymatni sinash uchun `hisobla(x)` funksiyasiga beriladigan sonni almashtiring.

## 1. [Issiqlik sig‘imi va RC zanjiri](01_issiqlik.py)

Jismning issiqlik sig‘imi 4 kJ/K, almashinuvi 1 kJ/(min·K). Quvvat 8#sin#(0,5t) kJ/min. Dastlabki farq 30 K. Oltinchi minutdagi farqni toping.

**Kirish** — vaqt, min. **Natija** — harorat farqi, k.

Namuna uchun `x = 6`. Hisob natijasi **10,8017**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 2. [Prujinali yuk va RLC konturi](02_rlc.py)

Induktivlik 2 H, qarshilik 3 Ω va sig‘im 0,125 F. Manba uzilgan, zaryad 1 C, tok nol. 0,9 s dagi zaryadni hisoblang.

**Kirish** — vaqt, s. **Natija** — zaryad, c.

Namuna uchun `x = 0.9`. Hisob natijasi **0,1552**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 3. [Issiqlik va elektr tarmoqlarida tugun usuli](03_tarmoq.py)

Birinchi tugun 90 °C manbaga 3 W/K bilan, ikkinchisi 20 °C muhitga 2 W/K bilan bog‘langan. Tugunlararo o‘tkazuvchanlik 2 W/K. Haroratlarni toping.

**Kirish** — bog‘lanish, w/k. **Natija** — birinchi harorat, °c.

Namuna uchun `x = 2`. Hisob natijasi **72,5**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 4. [Relaksatsiya vaqtini tajribadan tiklash](04_teskari.py)

Manba uzilgandan 6 s o‘tgach, kuchlanish dastlabkining 45 foiziga tushdi. Xuddi shunday sovuvchi jism uchun vaqt doimiysini aniqlang.

**Kirish** — qoldiq ulush. **Natija** — vaqt doimiysi, s.

Namuna uchun `x = 0.45`. Hisob natijasi **7,514**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 5. [Gidravlik analogiyaning chiziqlilik chegarasi](05_gidravlika.py)

Idishdan chiqish sath ildiziga mutanosib. Boshlang‘ich balandlik 4 m. Uch minutdagi sathni topib, chiziqli relaksatsiya bilan farqni tushuntiring.

**Kirish** — vaqt, min. **Natija** — sath, m.

Namuna uchun `x = 3`. Hisob natijasi **1,96**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.
