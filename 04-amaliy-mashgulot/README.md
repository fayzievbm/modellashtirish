# 4-amaliy mashg‘ulot. Variatsion prinsiplar yordamida masalalar yechish

Funksionalni aniqlash, chegaraviy shartni saqlaydigan o‘zgarishni tanlash va minimumni tekshirish.

Har bir fayl alohida ishlaydi. Python 3 standart kutubxonasi yetarli. Kerakli dasturni yuklab, IDLE muharririda F5 ni bosing yoki terminalda quyidagi buyruqni bajaring.

```bash
python 01_yol.py
```

Birinchi natija yechilgan misolga tegishli. So‘ng grafik uchun yetti nuqta hisoblanadi. Yangi qiymatni sinash uchun `hisobla(x)` funksiyasiga beriladigan sonni almashtiring.

## 1. [Ikki nuqta orasidagi eng qisqa yo‘l](01_yol.py)

Ikki nuqtaning balandlik farqi 3 m, gorizontal masofasi 4 m. Ularni tutashtiruvchi eng qisqa egri chiziqni toping.

**Kirish** — gorizontal masofa, m. **Natija** — eng qisqa yo‘l, m.

Namuna uchun `x = 4`. Hisob natijasi **5**.

Har qanday siniq yo‘l uzunligi uchburchak tengsizligiga ko‘ra kamida 5 m. Tenglik segment bo‘ylab to‘g‘ri yurilganda yuz beradi.

## 2. [Eng kichik gradient energiyasi](02_dirixle.py)

Uzunligi 2 bo‘lgan oraliqda funksiya 0 dan 4 gacha o‘zgaradi. Hosila kvadratining integralini minimallashtiring.

**Kirish** — oxirgi qiymat. **Natija** — minimum.

Namuna uchun `x = 4`. Hisob natijasi **8**.

Chekkalarda nol bo‘lgan qo‘shimcha kiritilsa, aralash had integrali nol chiqadi. Qolgan qo‘shimcha hosila kvadratining integrali manfiy bo‘la olmaydi.

## 3. [Rits usulida eng yaxshi parametr](03_sinov.py)

Birlik oraliqda ikki uchi mahkamlangan tizim uchun sinov shakli parabola. Bir tekis yuk parametri 3. Optimal amplitudani toping.

**Kirish** — yuk parametri. **Natija** — optimal amplituda.

Namuna uchun `x = 3`. Hisob natijasi **1,5**.

Ikkinchi hosila 1/3 ga teng va musbat. Amplituda koeffitsiyentini markazdagi siljish bilan adashtirmang.

## 4. [Qaytish nuqtasini tanlash](04_qaytish.py)

Yorug‘lik manbai tekis ko‘zgudan 2 m, qabul qiluvchi 6 m uzoqda. Proyeksiyalari oralig‘i 8 m. Eng qisqa qaytish yo‘lini topuvchi koordinatani aniqlang.

**Kirish** — gorizontal masofa, m. **Natija** — nuqta koordinatasi, m.

Namuna uchun `x = 8`. Hisob natijasi **2**.

Birinchi gorizontal masofa 2 m, ikkinchisi 6 m. Har ikki masofaning tegishli balandlikka nisbati teng.

## 5. [Diskret variatsion masala](05_tugun.py)

Uchta tugunning chekka qiymatlari 2 va 6. Qo‘shni qiymatlar farqlari kvadratlari yig‘indisini minimallashtiruvchi o‘rta qiymatni toping.

**Kirish** — o‘ng chegara. **Natija** — optimal tugun.

Namuna uchun `x = 6`. Hisob natijasi **4**.

Ikkinchi hosila 4. Optimal qiymatda yig‘indi 8, tugunni bir birlik sursak 10 chiqadi.
