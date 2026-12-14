# 2-amaliy mashg‘ulot. Matematik modelni ifodalash shakllari va qurish usullari

Bir jarayonni so‘z, jadval, grafik, formula va algoritm yordamida ifodalash. Ma’lumotga mos model tanlash.

Har bir fayl alohida ishlaydi. Python 3 standart kutubxonasi yetarli. Kerakli dasturni yuklab, IDLE muharririda F5 ni bosing yoki terminalda quyidagi buyruqni bajaring.

```bash
python 01_tolqin.py
```

Birinchi natija yechilgan misolga tegishli. So‘ng grafik uchun yetti nuqta hisoblanadi. Yangi qiymatni sinash uchun `hisobla(x)` funksiyasiga beriladigan sonni almashtiring.

## 1. [Stadion bo‘ylab tarqalgan to‘lqin](01_tolqin.py)

Birinchi qator hozir turdi. Har bir keyingi qator 0,4 s kechikib turadi. Yettinchi qator qachon turadi?

**Kirish** — qator raqami. **Natija** — kechikish, s.

Namuna uchun `x = 7`. Hisob natijasi **2,4**.

Agar qatorlar oralig‘i 0,8 m bo‘lsa, signal 4,8 m ni 2,4 s da bosadi. Bu 2 m/s tezlikka mos.

## 2. [Ikki kuzatuvdan tarifni topish](02_tarif.py)

Taksi 2 km uchun 10 000 so‘m, 8 km uchun 22 000 so‘m oladi. Bir xil kilometr narxida 6 km to‘lovini aniqlang.

**Kirish** — masofa, km. **Natija** — to‘lov, so‘m.

Namuna uchun `x = 6`. Hisob natijasi **18000**.

Tekshiruv uchun 8 km ni qo‘ysak 22 000 so‘m kelib chiqadi. Nolinchi masofadagi qiymat modeldagi boshlang‘ich to‘lovdir.

## 3. [Datchik jadvalida yetishmagan qiymat](03_oraliq.py)

Datchik boshida 18 °C, 12-minutda 42 °C ko‘rsatdi. Shu oraliqda harorat tekis oshgan bo‘lsa, 6-minutdagi qiymatni toping.

**Kirish** — vaqt, min. **Natija** — harorat, °c.

Namuna uchun `x = 6`. Hisob natijasi **30**.

Oraliq o‘rtasidagi qiymat ikki chekka qiymatning o‘rtachasiga teng. Jarayon tekis kechmasa, bu faqat baho bo‘ladi.

## 4. [Pog‘onali to‘lov modeli](04_sarf.py)

Shartli tarifda dastlabki 6 m³ suvning har kub metri 1000 so‘m, ortiqcha qismi 1500 so‘m. 8 m³ uchun hisobni tuzing.

**Kirish** — sarf, m³. **Natija** — to‘lov, so‘m.

Namuna uchun `x = 8`. Hisob natijasi **9000**.

6 m³ da ikkala hisoblash qoidasi bir qiymat beradi. Grafik shu nuqtada uzilmaydi, lekin uning qiyaligi o‘zgaradi.

## 5. [Rekurrent qoidadan algoritmga](05_algoritm.py)

Jamg‘armada 100 ming so‘m bor. Har bosqichda avval 5 foiz qo‘shiladi, keyin 10 ming so‘m kiritiladi. Uch bosqichdan keyingi summani toping.

**Kirish** — bosqich raqami. **Natija** — jamg‘arma, ming so‘m.

Namuna uchun `x = 3`. Hisob natijasi **147,2875**.

Dastlab badal kiritilsa, birinchi natija 115,5 bo‘lar edi. Shuning uchun dasturdagi amallar ketma-ketligi tekshiriladi.
