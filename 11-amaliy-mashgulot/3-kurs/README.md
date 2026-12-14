# 11-amaliy mashg‘ulot. Populyatsiyalarning turlararo raqobati va o‘zaro ta’siri

Turlararo ta’sir ishoralaridan model tuzish, izoklinalarni topish va muvozanatlarni mahalliy tahlil qilish.

Har bir fayl alohida ishlaydi. Python 3 standart kutubxonasi yetarli. Kerakli dasturni yuklab, IDLE muharririda F5 ni bosing yoki terminalda quyidagi buyruqni bajaring.

```bash
python 01_izoklina.py
```

Birinchi natija yechilgan misolga tegishli. So‘ng grafik uchun yetti nuqta hisoblanadi. Yangi qiymatni sinash uchun `hisobla(x)` funksiyasiga beriladigan sonni almashtiring.

## 1. [Birga yashash muvozanati](01_izoklina.py)

Ikki tur alohida yashaganda sig‘imlar 100 va 80. Birinchi turga ikkinchisining ta’siri 0,4, teskari ta’sir 0,25. Musbat muvozanatni toping.

**Kirish** — raqobat koeffitsiyenti. **Natija** — birinchi tur zichligi.

Namuna uchun `x = 0.4`. Hisob natijasi **75,5556**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 2. [Raqobat dinamikasi va invariant soha](02_dinamika.py)

1-misol shartlarida o‘sish koeffitsiyentlari 0,6 va 0,5. Boshlang‘ich zichliklar 30 va 50. Uch vaqt birligidan keyingi holatni hisoblang.

**Kirish** — vaqt. **Natija** — birinchi tur zichligi.

Namuna uchun `x = 3`. Hisob natijasi **55,1145**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 3. [Simmetrik raqobatning kritik chegarasi](03_ustunlik.py)

Birlik sig‘im va birlik o‘sishli ikki turning raqobat koeffitsiyentlari 0,9. Simmetrik muvozanatning barqarorligini aniqlang.

**Kirish** — raqobat darajasi. **Natija** — spektral abssissa.

Namuna uchun `x = 0.9`. Hisob natijasi **−0,0526**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 4. [To‘yinuvchi o‘zaro foyda](04_mutualizm.py)

Simmetrik turlar uchun jon boshiga o‘sish 1−u+xv/(1+v). Foyda koeffitsiyenti 0,8. Simmetrik musbat muvozanatni toping.

**Kirish** — ta’sir kuchi. **Natija** — muvozanat zichligi.

Namuna uchun `x = 0.8`. Hisob natijasi **1,477**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 5. [Bir tomonlama foyda va kechikkan javob](05_hamkorlik.py)

Ikkinchi tur mustaqil logistik o‘sadi. U birinchi turning jon boshiga o‘sishini o‘z zichligining yarmiga oshiradi. Boshlang‘ich holat (0,4;0,2). Uch birlik vaqtdagi zichliklarni aniqlang.

**Kirish** — vaqt. **Natija** — birinchi tur zichligi.

Namuna uchun `x = 3`. Hisob natijasi **1,1776**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.
