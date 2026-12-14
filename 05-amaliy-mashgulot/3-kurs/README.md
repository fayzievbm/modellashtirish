# 5-amaliy mashg‘ulot. Massa va impulsning saqlanish qonunlari asosida matematik modellar tuzish

Nazorat hajmiga kiruvchi va undan chiquvchi oqimlar yordamida massa, konsentratsiya va kuchni hisoblash.

Har bir fayl alohida ishlaydi. Python 3 standart kutubxonasi yetarli. Kerakli dasturni yuklab, IDLE muharririda F5 ni bosing yoki terminalda quyidagi buyruqni bajaring.

```bash
python 01_aralashma.py
```

Birinchi natija yechilgan misolga tegishli. So‘ng grafik uchun yetti nuqta hisoblanadi. Yangi qiymatni sinash uchun `hisobla(x)` funksiyasiga beriladigan sonni almashtiring.

## 1. [O‘zgaruvchi hajmda massa balansi](01_aralashma.py)

50 litr suvda 200 g tuz bor. 2 g/l eritma 3 l/min tezlikda kiradi, aralashma 2 l/min chiqadi. 15 minutdagi tuz massasini toping.

**Kirish** — vaqt, min. **Natija** — tuz massasi, g.

Namuna uchun `x = 15`. Hisob natijasi **189,1716**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 2. [Ikki idish orasidagi almashinuv](02_tizim.py)

20 va 40 litrli idishlar har ikki tomonga 2 l/min eritma almashadi. Birinchiga yana 1 l/min toza suv kirib, shuncha aralashma chiqadi. Dastlab 60 va 0 g tuz bor. 9 minutdagi massalarni toping.

**Kirish** — vaqt, min. **Natija** — birinchi massa, g.

Namuna uchun `x = 9`. Hisob natijasi **20,0636**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 3. [Taqsimlangan tezlik va impuls oqimi](03_oqim.py)

Radiusi 2 cm quvurda suv zichligi 1000 kg/m³. Tezlik markazda 3 m/s, devorda nol. Nisbiy radiusning to‘rtinchi darajali profilida impuls oqimini hisoblang.

**Kirish** — profil darajasi. **Natija** — impuls oqimi, n.

Namuna uchun `x = 4`. Hisob natijasi **6,0319**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 4. [Tarmoqlangan quvurda sarf taqsimoti](04_ajralish.py)

Parallel tarmoqlar jami 6 l/s suv o‘tkazadi. Bosim yo‘qotishlari sarf bo‘yicha 2u^{2}+u va 3v^{2} kPa. Sarflarni toping.

**Kirish** — kirish, l/s. **Natija** — birinchi sarf, l/s.

Namuna uchun `x = 6`. Hisob natijasi **3,1948**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 5. [Quvur tirsagidagi tayanch reaksiyalari](05_tayanch.py)

Oqim 4 m/s gorizontal yo‘nalishdan 3 m/s vertikal yo‘nalishga buriladi. Sarf 5 kg/s. Og‘irlik va ortiqcha bosim yo‘q. Suyuqlikka ta’sir qiluvchi kuchlarni ikki yo‘nalishga ajrating.

**Kirish** — massa sarfi, kg/s. **Natija** — birinchi kuch, n.

Namuna uchun `x = 5`. Hisob natijasi **−31,25**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.
