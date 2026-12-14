# 2-amaliy mashg‘ulot. Matematik modelni ifodalash shakllari va qurish usullari

Bir jarayonni so‘z, jadval, grafik, formula va algoritm yordamida ifodalash. Ma’lumotga mos model tanlash.

Har bir fayl alohida ishlaydi. Python 3 standart kutubxonasi yetarli. Kerakli dasturni yuklab, IDLE muharririda F5 ni bosing yoki terminalda quyidagi buyruqni bajaring.

```bash
python 01_signal.py
```

Birinchi natija yechilgan misolga tegishli. So‘ng grafik uchun yetti nuqta hisoblanadi. Yangi qiymatni sinash uchun `hisobla(x)` funksiyasiga beriladigan sonni almashtiring.

## 1. [To‘lqin kechikishini regressiya bilan ifodalash](01_signal.py)

Stadionda 0, 5, 10, 20 va 30 m nuqtalarda to‘lqin 0,3, 1,2, 2,4, 4,1 va 6,5 s da qayd etildi. Tezlikni baholang va 15 m dagi vaqtni toping.

**Kirish** — masofa, m. **Natija** — kechikish, s.

Namuna uchun `x = 15`. Hisob natijasi **3,3086**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 2. [Kvadratik kalibrlashdan teskari xaritaga](02_datchik.py)

Datchik 0, 50, 100 °C da 1, 4, 9 V ko‘rsatdi. Kvadratik interpolyant tuzing. 4 V signalga mos haroratni tiklang.

**Kirish** — signal, v. **Natija** — harorat, °c.

Namuna uchun `x = 4`. Hisob natijasi **50**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 3. [Bo‘lakli tarifning uzluksizligi](03_bolak.py)

Abonent to‘lovisiz tarifda dastlabki 7 m³ uchun bir stavka, ortiqcha qism uchun boshqa stavka amal qiladi. 3 va 12 m³ to‘lovlari 9 va 51 ming so‘m. Stavkalarni tiklang.

**Kirish** — chegara, m³. **Natija** — ikkinchi stavka, ming so‘m/m³.

Namuna uchun `x = 7`. Hisob natijasi **6**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 4. [To‘yingan teskari aloqa algoritmi](04_rekursiya.py)

Dastlabki holat 2. Har qadamda 70% saqlanadi. Qo‘shimcha kirim 6 ning holatga bir qo‘shilgan qiymatga nisbatidir. Oltinchi holatni toping.

**Kirish** — qadam raqami. **Natija** — holat.

Namuna uchun `x = 6`. Hisob natijasi **3,9891**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 5. [Sarf grafigidan yig‘indi hajmga](05_oqim.py)

Sarf 10 m³/soatdan boshlanib eksponensial kamayadi. Unga davri 2 soat, nisbiy amplitudasi 0,2 bo‘lgan sinusoidal omil qo‘shilgan. So‘nish 0,4 bo‘lsa, 4 soatlik hajmni toping.

**Kirish** — so‘nish, 1/soat. **Natija** — hajm, m³.

Namuna uchun `x = 0.4`. Hisob natijasi **20,4526**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.
