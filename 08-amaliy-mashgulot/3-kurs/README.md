# 8-amaliy mashg‘ulot. Mexanik modellarni variatsion prinsip va saqlanish qonunlaridan keltirib chiqarish

Umumlashgan koordinatani tanlash, Lagranj funksiyasidan harakat tenglamasini olish va saqlanuvchi kattalikni topish.

Har bir fayl alohida ishlaydi. Python 3 standart kutubxonasi yetarli. Kerakli dasturni yuklab, IDLE muharririda F5 ni bosing yoki terminalda quyidagi buyruqni bajaring.

```bash
python 01_mayatnik.py
```

Birinchi natija yechilgan misolga tegishli. So‘ng grafik uchun yetti nuqta hisoblanadi. Yangi qiymatni sinash uchun `hisobla(x)` funksiyasiga beriladigan sonni almashtiring.

## 1. [Nochiziqli mayatnik uchun Lagranj tenglamasi](01_mayatnik.py)

Uzunligi 1 m mayatnik 1 rad dan tinch qo‘yildi. Variatsion prinsip asosida 0,6 s dagi burchakni toping.

**Kirish** — vaqt, s. **Natija** — burchak, rad.

Namuna uchun `x = 0.6`. Hisob natijasi **−0,1945**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 2. [Siklik koordinata va samarali potensial](02_orbita.py)

Birlik massali nuqta markaziy U(r)=r^{2}+r^{4}/4 maydonda harakat qiladi. Impuls momenti 4. Aylanma harakat radiusini toping.

**Kirish** — impuls momenti. **Natija** — muvozanat radiusi.

Namuna uchun `x = 4`. Hisob natijasi **1,4142**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 3. [Bog‘langan koordinatalar va massa matritsasi](03_massa.py)

T=q′^{2}+xq′s′+s′^{2}/2, U=1,5q^{2}+s^{2}. Boshlang‘ich koordinatalar 1 va −1. Bog‘lanish 0,4 bo‘lsa, tezlanishlarni toping.

**Kirish** — bog‘lanish. **Natija** — birinchi tezlanish.

Namuna uchun `x = 0.4`. Hisob natijasi **−2,0652**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 4. [Sinov yo‘lida harakat integrali](04_ta_sir.py)

Birlik vaqtda q=x#sin#(πt) yo‘l uchun L=q′^{2}/2−2q^{2}−q^{4}. Amplituda 0,4 bo‘lsa, harakat integralini hisoblang.

**Kirish** — amplituda. **Natija** — harakat integrali.

Namuna uchun `x = 0.4`. Hisob natijasi **0,2252**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 5. [Teskari mayatnik muvozanatining spektri](05_spektr.py)

Birlik massa va uzunlikli mayatnik yuqori holatda burama prujina bilan ushlanadi. So‘nish 0,6, bikrlik 10. Muvozanatning mahalliy barqarorligini tekshiring.

**Kirish** — bikrlik. **Natija** — spektral abssissa.

Namuna uchun `x = 10`. Hisob natijasi **−0,3**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.
