# 13-amaliy mashg‘ulot. Raqobatning ayrim matematik modellariga doir masalalar

Cheklangan resurs va bozor uchun raqobat modellarini tuzish, muvozanatning yagonaligi va dinamik turg‘unligini farqlash.

Har bir fayl alohida ishlaydi. Python 3 standart kutubxonasi yetarli. Kerakli dasturni yuklab, IDLE muharririda F5 ni bosing yoki terminalda quyidagi buyruqni bajaring.

```bash
python 01_kurno.py
```

Birinchi natija yechilgan misolga tegishli. So‘ng grafik uchun yetti nuqta hisoblanadi. Yangi qiymatni sinash uchun `hisobla(x)` funksiyasiga beriladigan sonni almashtiring.

## 1. [Kurno duopoliyasida muvozanat](01_kurno.py)

Talab narxi P=100−u−v. Birlik xarajatlar mos ravishda 25 va 20. Korxonalar hajmni bir vaqtda tanlaydi. Ichki muvozanatni hisoblang.

**Kirish** — birinchi xarajat. **Natija** — birinchi hajm.

Namuna uchun `x = 25`. Hisob natijasi **23,3333**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 2. [Bir vaqtda yangilanadigan javoblar](02_moslashuv.py)

Eng yaxshi javoblar qiyaligi −0,5. Korxonalar o‘z hajmini javob tomon uzluksiz 0,8 koeffitsiyent bilan o‘zgartiradi. Muvozanatdan og‘ishlar qanday so‘nadi?

**Kirish** — moslashuv tezligi. **Natija** — spektral abssissa.

Namuna uchun `x = 0.8`. Hisob natijasi **−0,4**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 3. [Nochiziqli xarajat va simmetrik muvozanat](03_xarajat.py)

Narx x−u−v, har bir korxona xarajati 10u+0,1u^{3}. Talab parametri 70 bo‘lsa, simmetrik muvozanatni toping.

**Kirish** — talab parametri. **Natija** — bitta korxona hajmi.

Namuna uchun `x = 70`. Hisob natijasi **10**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 4. [Bozor ulushining replikator modeli](04_bozor.py)

Birinchi xizmat ulushi dastlab 0,2. Uning ikkinchisiga nisbatan ustunligi 0,9−1,5u. Uch vaqt birligidan so‘ng ulushni hisoblang.

**Kirish** — vaqt. **Natija** — birinchi ulush.

Namuna uchun `x = 3`. Hisob natijasi **0,4499**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 5. [Ikki tur raqobatida boshlang‘ich ustunlik](05_resurs.py)

Birlik sig‘imli ikki turda turlararo raqobat koeffitsiyenti 1,4. Boshlang‘ich zichliklar 0,52 va 0,48. Uch birlik vaqtdan keyin ustunlik saqlanadimi?

**Kirish** — vaqt. **Natija** — birinchi zichlik.

Namuna uchun `x = 3`. Hisob natijasi **0,4489**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.
