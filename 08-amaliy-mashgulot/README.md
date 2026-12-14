# 8-amaliy mashg‘ulot. Mexanik modellarni variatsion prinsip va saqlanish qonunlaridan keltirib chiqarish

Umumlashgan koordinatani tanlash, Lagranj funksiyasidan harakat tenglamasini olish va saqlanuvchi kattalikni topish.

Har bir fayl alohida ishlaydi. Python 3 standart kutubxonasi yetarli. Kerakli dasturni yuklab, IDLE muharririda F5 ni bosing yoki terminalda quyidagi buyruqni bajaring.

```bash
python 01_prujina.py
```

Birinchi natija yechilgan misolga tegishli. So‘ng grafik uchun yetti nuqta hisoblanadi. Yangi qiymatni sinash uchun `hisobla(x)` funksiyasiga beriladigan sonni almashtiring.

## 1. [Prujinali tizimning xususiy chastotasi](01_prujina.py)

2 kg yuk 32 N/m prujinada ishqalanishsiz tebranadi. Lagranj tenglamasidan burchak chastotasini toping.

**Kirish** — bikrlik, n/m. **Natija** — burchak chastotasi, rad/s.

Namuna uchun `x = 32`. Hisob natijasi **4**.

Davr taxminan 1,571 s. Bikrlik to‘rt marta ortganda burchak chastotasi ikki marta ortadi.

## 2. [Qiya tekislikdagi erkin koordinata](02_qiya.py)

Jism ishqalanishsiz 30° qiya tekislikda sirpanadi. Pastga yo‘nalgan koordinatada tezlanishni toping. Erkin tushish tezlanishi 9,81 m/s².

**Kirish** — qiyalik, gradus. **Natija** — tezlanish, m/s².

Namuna uchun `x = 30`. Hisob natijasi **4,905**.

Gorizontal tekislikda tezlanish nolga teng. Natija massaga bog‘liq emas.

## 3. [Siklik koordinata va impuls momenti](03_aylanish.py)

Massasi 2 kg nuqta markaziy kuch ta’sirida harakatlanadi. Impuls momenti 9 kg·m²/s. Radius 1,5 m da burchak tezligini toping.

**Kirish** — radius, m. **Natija** — burchak tezligi, rad/s.

Namuna uchun `x = 1.5`. Hisob natijasi **2**.

Urinma tezlik 3 m/s. Massa, radius va urinma tezlik ko‘paytmasi berilgan 9 qiymatni qaytaradi.

## 4. [Mayatnikning burchak tezlanishi](04_mayatnik.py)

Uzunligi 1,5 m matematik mayatnik vertikaldan 15° og‘gan. Og‘ish ortadigan yo‘nalish musbat. Burchak tezlanishini hisoblang.

**Kirish** — burchak, gradus. **Natija** — burchak tezlanishi, rad/s².

Namuna uchun `x = 15`. Hisob natijasi **−1,6927**.

Manfiy ishora tezlanish muvozanatga yo‘nalganini bildiradi. Burchak ishorasi almashsa, tezlanish ham ishorasini almashtiradi.

## 5. [Dumalashda energiya integrali](05_disk.py)

Bir jinsli disk tinch holatdan sirpanmasdan dumalab, 0,3 m pastga tushdi. Markaz tezligini toping. Yo‘qotishlarni e’tiborsiz qoldiring.

**Kirish** — balandlik, m. **Natija** — markaz tezligi, m/s.

Namuna uchun `x = 0.3`. Hisob natijasi **1,9809**.

Disk massasini yoki radiusini o‘zgartirish tezlikni o‘zgartirmaydi. Buning uchun disk bir jinsli va dumalash sirpanishsiz bo‘lishi zarur.
