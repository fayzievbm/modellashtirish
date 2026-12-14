# 7-amaliy mashg‘ulot. Harakat miqdorining saqlanish qonuni asosida modellar tuzish

Yopiq tizim va tashqi impuls ta’siridagi tizimni farqlash, tezliklarning yo‘nalishini hisobga olish.

Har bir fayl alohida ishlaydi. Python 3 standart kutubxonasi yetarli. Kerakli dasturni yuklab, IDLE muharririda F5 ni bosing yoki terminalda quyidagi buyruqni bajaring.

```bash
python 01_birikish.py
```

Birinchi natija yechilgan misolga tegishli. So‘ng grafik uchun yetti nuqta hisoblanadi. Yangi qiymatni sinash uchun `hisobla(x)` funksiyasiga beriladigan sonni almashtiring.

## 1. [Ikki aravachaning birikishi](01_birikish.py)

3 kg aravacha 4 m/s tezlikda borib, tinch turgan 2 kg aravachaga ulanadi. Umumiy tezlikni toping.

**Kirish** — birinchi tezlik, m/s. **Natija** — umumiy tezlik, m/s.

Namuna uchun `x = 4`. Hisob natijasi **2,4**.

Birikishdan keyingi impuls 12 kg·m/s. Kinetik energiya esa 24 J dan 14,4 J gacha kamayadi.

## 2. [Muz ustida ikki sportchi](02_muz.py)

60 kg va 75 kg ikki sportchi dastlab tinch. Birinchisi itarilishdan keyin o‘ngga 1,5 m/s tezlik oldi. Ikkinchisi qanday harakatlanadi?

**Kirish** — birinchi tezlik, m/s. **Natija** — ikkinchi tezlik, m/s.

Namuna uchun `x = 1.5`. Hisob natijasi **−1,2**.

Manfiy ishora chap tomonni bildiradi. Massasi katta sportchining tezlik moduli kichikroq chiqdi.

## 3. [Koptokning devordan qaytishi](03_koptok.py)

0,25 kg koptok devorga 4 m/s tezlikda tik keladi. Qaytishdagi tezlik moduli dastlabki tezlikning 80 foizi. Koptok impulsining o‘zgarishini toping.

**Kirish** — kelish tezligi, m/s. **Natija** — impuls o‘zgarishi, n·s.

Namuna uchun `x = 4`. Hisob natijasi **−1,8**.

Tezlik yo‘nalishi almashganidan impuls o‘zgarishining moduli kelish impulsidan katta.

## 4. [Elastik urilishda tezlik almashinuvi](04_elastik.py)

2 kg jism 3 m/s bilan kelib, tinch 1 kg jismga markaziy elastik uriladi. Ikkinchi jism tezligini toping.

**Kirish** — kelish tezligi, m/s. **Natija** — ikkinchi tezlik, m/s.

Namuna uchun `x = 3`. Hisob natijasi **4**.

Birinchi jism 1 m/s bilan davom etadi. Yakuniy energiya 1 J va 8 J yig‘indisidan iborat. Dastlab ham 9 J edi.

## 5. [Massalar markazi harakati](05_markaz.py)

2 kg yuk boshida 0 m da, 3 kg yuk 10 m da. Tezliklari mos ravishda 4 va −1 m/s. Tashqi kuchsiz tizim markazini 3 s dan so‘ng toping.

**Kirish** — vaqt, s. **Natija** — markaz koordinatasi, m.

Namuna uchun `x = 3`. Hisob natijasi **9**.

Jismlar bir-biriga ta’sir qilmasa, 3 s da koordinatalari 12 va 7 m. Ularning og‘irlikli o‘rtachasi ham 9 m.
