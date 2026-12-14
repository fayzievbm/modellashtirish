# 1-amaliy mashg‘ulot. Model va modellashtirish tushunchalari

Tajriba ma’lumotlaridan model tanlash, parametrlarni aniqlash va prognozning ishonchliligini tekshirish.

Har bir fayl alohida ishlaydi. Python 3 standart kutubxonasi yetarli. Kerakli dasturni yuklab, IDLE muharririda F5 ni bosing yoki terminalda quyidagi buyruqni bajaring.

```bash
python 01_zaxira.py
```

Birinchi natija yechilgan misolga tegishli. So‘ng grafik uchun yetti nuqta hisoblanadi. Yangi qiymatni sinash uchun `hisobla(x)` funksiyasiga beriladigan sonni almashtiring.

## 1. [Ombor sarfini kuzatuvlardan baholash](01_zaxira.py)

0–4-kunlarda omborda 361, 332, 297, 275 va 233 kg un bor edi. Kirim kuniga 25 kg. Doimiy o‘rtacha sarfni baholang. 3-kun uchun modelni tekshiring.

**Kirish** — vaqt, kun. **Natija** — zaxira, kg.

Namuna uchun `x = 3`. Hisob natijasi **268,3**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 2. [Cheklangan resurs va doimiy chiqim](02_zichlik.py)

Yopiq hududda 120 bosh hayvon bor. Yillik tabiiy o‘sish koeffitsiyenti 0,6, sig‘im 600 bosh. Har yili bir tekis 50 bosh ko‘chiriladi. Uch yillik prognozni toping.

**Kirish** — vaqt, yil. **Natija** — kutiladigan son.

Namuna uchun `x = 3`. Hisob natijasi **159,5**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 3. [Vaqt cheklovidan tezlikni tiklash](03_safar.py)

Yo‘lning 80 km qismida tezlik o‘zgarmas, keyingi 60 km da 10 km/soatga past. Tanaffus 15 minut. Jami 2,75 soatda yetib borish uchun birinchi tezlikni aniqlang.

**Kirish** — yo‘l vaqti, soat. **Natija** — tezlik, km/soat.

Namuna uchun `x = 2.75`. Hisob natijasi **60,7308**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 4. [Silindrik idishning optimal shakli](04_idish.py)

Yopiq silindr hajmi 4 litr. Material sarfini kamaytiruvchi radius va balandlik nisbatini toping. Devor qalinligi o‘zgarmas.

**Kirish** — hajm, litr. **Natija** — radius, dm.

Namuna uchun `x = 4`. Hisob natijasi **0,8603**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 5. [Yog‘in vaqtida suv omborining to‘lishi](05_yomgir.py)

Boshlang‘ich hajm 2 m³. Kiruvchi sarf dastlab 8 m³/soat bo‘lib, eksponensial ravishda soatiga 0,5 koeffitsiyent bilan kamayadi. Chiqim hajmga mutanosib, koeffitsiyent 0,3. 1,5 soatdagi hajmni toping.

**Kirish** — vaqt, soat. **Natija** — hajm, m³.

Namuna uchun `x = 1.5`. Hisob natijasi **7,8857**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.
