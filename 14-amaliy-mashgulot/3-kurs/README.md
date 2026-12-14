# 14-amaliy mashg‘ulot. Epidemiya tarqalishining matematik modeli

SIR sistemasida invariant sohani aniqlash, cho‘qqi va chegaraviy holatni topish, sonli sxemaning xatosini tekshirish.

Har bir fayl alohida ishlaydi. Python 3 standart kutubxonasi yetarli. Kerakli dasturni yuklab, IDLE muharririda F5 ni bosing yoki terminalda quyidagi buyruqni bajaring.

```bash
python 01_sir.py
```

Birinchi natija yechilgan misolga tegishli. So‘ng grafik uchun yetti nuqta hisoblanadi. Yangi qiymatni sinash uchun `hisobla(x)` funksiyasiga beriladigan sonni almashtiring.

## 1. [Uch bo‘limdan ikki tenglamaga o‘tish](01_sir.py)

Dastlab moyil va faol ulushlar 0,96 va 0,04. O‘tish koeffitsiyentlari 0,6 va 0,2. Oltinchi vaqt birligidagi uchala ulushni hisoblang.

**Kirish** — vaqt. **Natija** — moyil ulush.

Namuna uchun `x = 6`. Hisob natijasi **0,6189**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 2. [Faza egri chizig‘i va maksimal ulush](02_choqqi.py)

1-misolda vaqtni yo‘qotib, faol ulushning eng katta qiymatini toping. Faza egri chizig‘i bo‘ylab sonli integrallang.

**Kirish** — moyil ulush. **Natija** — faol ulush.

Namuna uchun `x = 0.3333333333333333`. Hisob natijasi **0,3141**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 3. [Yakuniy holatning oshkormas tenglamasi](03_chegara.py)

Dastlabki moyil ulush 0,9, qolganlar faol. Koeffitsiyentlar nisbati 3. Faol ulush nolga intilganda moyil ulush limitini toping.

**Kirish** — boshlang‘ich moyil ulush. **Natija** — yakuniy moyil ulush.

Namuna uchun `x = 0.9`. Hisob natijasi **0,0524**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 4. [Faol holatdan chiqishning diskret modeli](04_tiklanish.py)

Yangi o‘tishlar tugagach, faol ulush 0,4. Uzluksiz chiqish koeffitsiyenti 0,2. Birlik qadamli Eyler formulasidan oltinchi qiymatni toping.

**Kirish** — qadam raqami. **Natija** — faol ulush.

Namuna uchun `x = 6`. Hisob natijasi **0,1049**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 5. [Yangilanishli sistemada ichki muvozanat](05_almashinuv.py)

S′=x(1−S)−0,6SI va I′=0,6SI−(0,2+x)I. Yangilanish sur’ati 0,08 bo‘lsa, ichki muvozanatning lokal turini aniqlang.

**Kirish** — yangilanish sur’ati. **Natija** — spektral abssissa.

Namuna uchun `x = 0.08`. Hisob natijasi **−0,0857**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.
