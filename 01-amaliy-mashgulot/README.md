# 1-amaliy mashg‘ulot. Model va modellashtirish tushunchalari

Real vaziyatdan zarur kattaliklarni ajratish, ular orasidagi bog‘lanishni yozish va model bashoratini tekshirish.

Har bir fayl alohida ishlaydi. Python 3 standart kutubxonasi yetarli. Kerakli dasturni yuklab, IDLE muharririda F5 ni bosing yoki terminalda quyidagi buyruqni bajaring.

```bash
python 01_ombor.py
```

Birinchi natija yechilgan misolga tegishli. So‘ng grafik uchun yetti nuqta hisoblanadi. Yangi qiymatni sinash uchun `hisobla(x)` funksiyasiga beriladigan sonni almashtiring.

## 1. [Ombordagi un zaxirasi](01_ombor.py)

Omborda 360 kg un bor. Har kuni 25 kg un keladi va 55 kg sarflanadi. Uchinchi kun oxirida qancha un qoladi?

**Kirish** — vaqt, kun. **Natija** — qoldiq, kg.

Namuna uchun `x = 3`. Hisob natijasi **270**.

Uch kunda 75 kg un keldi, 165 kg sarflandi. Qoldiq bilan sarf yig‘indisi boshlang‘ich zaxira va kirim yig‘indisiga teng.

## 2. [Chorva sonining yillik o‘sishi](02_chorva.py)

Xo‘jalikda 500 bosh chorva bor. Har yili sof o‘sish yil boshidagi sonning 10 foiziga teng. Uch yil uchun bashorat tuzing.

**Kirish** — vaqt, yil. **Natija** — kutiladigan son, bosh.

Namuna uchun `x = 3`. Hisob natijasi **665,5**.

Hisob kutilmani beradi. Amaliy reja uchun taxminan 666 bosh olinadi. Har yili 50 bosh qo‘shish boshqa farazga asoslanadi.

## 3. [Safar vaqti va majburiy tanaffus](03_yol.py)

Avtobus 120 km yo‘l bosadi. Harakat paytidagi o‘rtacha tezlik 60 km/h. Yo‘lda 15 minut to‘xtaydi. Safar qancha davom etadi?

**Kirish** — tezlik, km/h. **Natija** — umumiy vaqt, min.

Namuna uchun `x = 60`. Hisob natijasi **135**.

135 minutdan tanaffusni ayirsak, ikki soat qoladi. Ikki soatda avtobus aynan 120 km yuradi.

## 4. [Bosmaxonada bir nusxa tannarxi](04_bosma.py)

Bosma qolipni tayyorlash 120 000 so‘m, har bir nusxani chop etish 800 so‘m turadi. 200 nusxada bitta nusxaning tannarxini toping.

**Kirish** — adad, nusxa. **Natija** — bir nusxa narxi, so‘m.

Namuna uchun `x = 200`. Hisob natijasi **1400**.

Tannarxning 600 so‘mi qolip ulushi. Adad ortgan sayin bu ulush kamayadi. Model faqat musbat butun adadda ma’noga ega.

## 5. [Yomg‘ir suvini yig‘ish](05_yomgir.py)

Tomning gorizontal proyeksiyasi 80 m². Yomg‘ir suvining 75 foizi idishga tushadi. 6 mm yog‘inda necha litr suv yig‘iladi?

**Kirish** — yog‘in, mm. **Natija** — yig‘ilgan suv, litr.

Namuna uchun `x = 6`. Hisob natijasi **360**.

Yig‘ilgan 360 litr va yo‘qotilgan 120 litr birgalikda 480 litrni beradi. Idish sig‘imi bundan kichik bo‘lsa, toshishni ham modellashtirish kerak.
