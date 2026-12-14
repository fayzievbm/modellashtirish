# 5-amaliy mashg‘ulot. Massa va impulsning saqlanish qonunlari asosida matematik modellar tuzish

Nazorat hajmiga kiruvchi va undan chiquvchi oqimlar yordamida massa, konsentratsiya va kuchni hisoblash.

Har bir fayl alohida ishlaydi. Python 3 standart kutubxonasi yetarli. Kerakli dasturni yuklab, IDLE muharririda F5 ni bosing yoki terminalda quyidagi buyruqni bajaring.

```bash
python 01_idish.py
```

Birinchi natija yechilgan misolga tegishli. So‘ng grafik uchun yetti nuqta hisoblanadi. Yangi qiymatni sinash uchun `hisobla(x)` funksiyasiga beriladigan sonni almashtiring.

## 1. [Idishdagi suv miqdori](01_idish.py)

Idishda 50 litr suv bor. Har minutda 9 litr kelib, 4 litr chiqadi. Olti minutdan keyingi hajmni toping.

**Kirish** — vaqt, min. **Natija** — hajm, litr.

Namuna uchun `x = 6`. Hisob natijasi **80**.

Olti minutda 54 litr kelgan va 24 litr chiqqan. Oxirgi hajm bilan chiqim yig‘indisi 104 litrga teng.

## 2. [Quvurning toraygan qismidagi tezlik](02_quvur.py)

Siqilmaydigan suyuqlik 10 cm² kesimdan 2 m/s tezlikda oqadi. Kesim 5 cm² gacha toraysa, tezlikni toping.

**Kirish** — chiqish yuzasi, cm². **Natija** — tezlik, m/s.

Namuna uchun `x = 5`. Hisob natijasi **4**.

Ikkala kesimda hajmiy sarf sekundiga 2 litrga teng. Kesim kamayganda oqim tezlashadi.

## 3. [Aralashtirgichdagi tuz massasi](03_tuz.py)

100 litr eritmada 200 g tuz bor. Minutiga 5 litr toza suv kirib, shuncha bir jinsli eritma chiqadi. 15 minutdan keyin qancha tuz qoladi?

**Kirish** — vaqt, min. **Natija** — tuz massasi, g.

Namuna uchun `x = 15`. Hisob natijasi **94,4733**.

Chiqayotgan tuz miqdori asta-sekin kamayadi. Har 20 minutdan so‘ng qoldiq avvalgi qiymatning taxminan 36,8 foizini tashkil qiladi.

## 4. [Suv oqimining plastinaga ta’siri](04_plastina.py)

Suv 5 cm² kesimdan 4 m/s tezlikda plastinaga tik kelib, uning sirti bo‘ylab tarqaladi. Suv zichligi 1000 kg/m³. Normal kuchni toping.

**Kirish** — tezlik, m/s. **Natija** — normal kuch, n.

Namuna uchun `x = 4`. Hisob natijasi **8**.

Tezlik ikki marta ortsa, ham massa sarfi, ham har bir kilogrammning impuls o‘zgarishi ikki marta ortadi.

## 5. [Oqimning to‘g‘ri burchakka burilishi](05_burilish.py)

Bir tekis suv oqimi gorizontal tekislikda sharqdan shimolga yo‘nalishini o‘zgartiradi. Tezlik moduli 3 m/s, sarf 4 kg/s. Oqimga ta’sir qilgan natijaviy kuchni toping.

**Kirish** — massa sarfi, kg/s. **Natija** — kuch moduli, n.

Namuna uchun `x = 4`. Hisob natijasi **16,9706**.

Tezlik moduli o‘zgarmagan bo‘lsa ham vektor o‘zgardi. Natijaviy kuch shimoli-g‘arb tomonga yo‘nalgan.
