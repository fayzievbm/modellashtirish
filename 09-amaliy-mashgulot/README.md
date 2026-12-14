# 9-amaliy mashg‘ulot. Ayrim mexanik sistemalarning modellari

Mexanik tizimning erkinlik darajalari, bog‘lanishlari va tebranish chastotalarini aniqlash.

Har bir fayl alohida ishlaydi. Python 3 standart kutubxonasi yetarli. Kerakli dasturni yuklab, IDLE muharririda F5 ni bosing yoki terminalda quyidagi buyruqni bajaring.

```bash
python 01_davr.py
```

Birinchi natija yechilgan misolga tegishli. So‘ng grafik uchun yetti nuqta hisoblanadi. Yangi qiymatni sinash uchun `hisobla(x)` funksiyasiga beriladigan sonni almashtiring.

## 1. [Kichik tebranishli mayatnik](01_davr.py)

Bir metr ipga osilgan mayatnik 5° dan qo‘yib yuborildi. Kichik tebranish davrini toping.

**Kirish** — uzunlik, m. **Natija** — davr, s.

Namuna uchun `x = 1`. Hisob natijasi **2,0061**.

Yigirmata to‘liq tebranish taxminan 40,12 s davom etadi. Bu natijani bitta davrdan ko‘ra aniqroq o‘lchash mumkin.

## 2. [Ikki parallel prujina](02_parallel.py)

Bikrliklari 120 va 80 N/m prujinalar parallel ulangan. Ularning o‘rnini bosuvchi prujina bikrligini toping.

**Kirish** — ikkinchi bikrlik, n/m. **Natija** — umumiy bikrlik, n/m.

Namuna uchun `x = 80`. Hisob natijasi **200**.

5 cm cho‘zilganda birinchi prujina 6 N, ikkinchisi 4 N kuch beradi. Yagona prujina ham 10 N kuch beradi.

## 3. [So‘nuvchi tebranish amplitudasi](03_sonish.py)

2 kg yukning prujinasi 50 N/m, qarshilik koeffitsiyenti 0,8 kg/s. Boshlang‘ich amplituda 10 cm. Uch sekunddan keyin amplituda qobig‘ini toping.

**Kirish** — vaqt, s. **Natija** — amplituda, cm.

Namuna uchun `x = 3`. Hisob natijasi **5,4881**.

Qobiq siljish modulining yuqori chegarasini beradi. Siljishning ayni vaqtdagi qiymati fazaga ham bog‘liq.

## 4. [Bog‘langan yuklarning qarama-qarshi tebranishi](04_boglanish.py)

Har biri 1 kg ikki yuk tashqi devorlarga 8 N/m prujinalar bilan ulangan. Yuklar orasidagi prujina 6 N/m. Qarama-qarshi tebranish chastotasini toping.

**Kirish** — bog‘lovchi bikrlik, n/m. **Natija** — chastota, rad/s.

Namuna uchun `x = 6`. Hisob natijasi **4,4721**.

Yuklar bir xil yo‘nalishda teng siljisa, o‘rta prujina cho‘zilmaydi. Bu shaklning chastotasi kichikroq.

## 5. [Mahkamlangan torning asosiy toni](05_tor.py)

Uzunligi 1,5 m torning chiziqli zichligi 0,01 kg/m, tarangligi 36 N. Asosiy tebranish chastotasini toping.

**Kirish** — taranglik, n. **Natija** — chastota, hz.

Namuna uchun `x = 36`. Hisob natijasi **20**.

Tor uzayganda chastota kamayadi. Taranglik to‘rt baravar oshirilsa, bir xil torda chastota ikki baravar ortadi.
