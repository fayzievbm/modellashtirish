# 3-amaliy mashg‘ulot. Tabiatning fundamental qonunlaridan matematik model tuzish

Tabiat qonunini tanlash, parametrlarni o‘lchov birliklariga moslashtirish va boshlang‘ich shartdan foydalanish.

Har bir fayl alohida ishlaydi. Python 3 standart kutubxonasi yetarli. Kerakli dasturni yuklab, IDLE muharririda F5 ni bosing yoki terminalda quyidagi buyruqni bajaring.

```bash
python 01_arava.py
```

Birinchi natija yechilgan misolga tegishli. So‘ng grafik uchun yetti nuqta hisoblanadi. Yangi qiymatni sinash uchun `hisobla(x)` funksiyasiga beriladigan sonni almashtiring.

## 1. [Aravachaga ta’sir qiluvchi kuchlar](01_arava.py)

Massasi 4 kg aravacha 1 m/s tezlikda ketmoqda. Tortish kuchi 14 N, unga qarshi kuch 6 N. Uch sekunddan keyingi tezlikni toping.

**Kirish** — vaqt, s. **Natija** — tezlik, m/s.

Namuna uchun `x = 3`. Hisob natijasi **7**.

Uch sekunddagi impuls o‘zgarishi 24 N·s. Bu natijaviy kuchning shu vaqt ichidagi impulsiga teng.

## 2. [Guk qonuni bo‘yicha cho‘zilish](02_guk.py)

Bikrligi 300 N/m prujinaga sekin 6 N kuch qo‘yildi. Muvozanatdagi cho‘zilishni toping.

**Kirish** — kuch, n. **Natija** — cho‘zilish, cm.

Namuna uchun `x = 6`. Hisob natijasi **2**.

Cho‘zilishni ikki baravar oshirish uchun kuch ham ikki baravar ortishi kerak. Bu xulosa elastiklik chegarasida o‘rinli.

## 3. [Suv ostidagi ortiqcha bosim](03_bosim.py)

Tinch suvda 3 m chuqurlikdagi bosim sirt bosimidan qanchaga katta? Zichlik 1000 kg/m³, erkin tushish tezlanishi 9,81 m/s².

**Kirish** — chuqurlik, m. **Natija** — bosim, kpa.

Namuna uchun `x = 3`. Hisob natijasi **29,43**.

Suv sirtida chuqurlik nol va ortiqcha bosim ham nol. Mutlaq bosimga sirt bosimi qo‘shiladi.

## 4. [Nyutonning sovish qonuni](04_sovish.py)

20 °C xonada 80 °C choy soviydi. Haroratlar farqi har 10 minutda ikki baravar kamayadi. 15 minutdan so‘ng choy haroratini toping.

**Kirish** — vaqt, min. **Natija** — harorat, °c.

Namuna uchun `x = 15`. Hisob natijasi **41,2132**.

10 va 20 minutlarda mos ravishda 50 va 35 °C chiqadi. Oraliqdagi 15-minut natijasi shu chegaralar ichida.

## 5. [Qarshilik va tok orasidagi bog‘lanish](05_om.py)

O‘zgarmas 12 V kuchlanish ostida 6 Ω ideal rezistordan o‘tuvchi tokni toping.

**Kirish** — qarshilik, ω. **Natija** — tok, a.

Namuna uchun `x = 6`. Hisob natijasi **2**.

Tok kvadratini qarshilikka ko‘paytirganda ham 24 W chiqadi. Qarshilik ikki marta ortsa, tok ikki marta kamayadi.
